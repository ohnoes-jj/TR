#!/usr/bin/env python3
"""Grade dated X trade calls against Binance USD-M 15m klines.
usage: audit_grade.py AUTHOR OUTDIR file1.txt [file2.txt ...]
Rules (conservative):
- fill: limit zone touched within FILL_H hours. long: candle low <= entry_hi, fill px = entry_hi (worse px). short mirrored (high >= entry_lo, px = entry_lo).
  single-entry calls: zone = that price. If price already beyond zone at post time it still needs a touch.
- cancelled: T1 or stop hit BEFORE fill -> excluded from win rate (never entered).
- after fill (fill candle included): stop and T1 in same candle -> LOSS (stop first).
- win = T1 touched before stop; loss = stop touched first; expired = neither within HOLD_D days (excluded from win rate, reported, plus MTM R).
- R = (T1-fill)/|fill-stop| for win, -1 for loss.
- ungradable: no binance symbol, price mismatch with market >25%, inconsistent levels, no stop/target.
"""
import sys,json,re,csv,math,time,subprocess,datetime as dt,os
sys.path.insert(0,'/workspace/T/2/_work')
from xload import load
from parse_calls import parse
FILL_H=24; HOLD_D=7
def klines(sym,start_ms,end_ms):
    out=[];cur=start_ms
    while cur<end_ms:
        url=f"https://fapi.binance.com/fapi/v1/klines?symbol={sym}&interval=15m&startTime={cur}&endTime={end_ms}&limit=1500"
        p=subprocess.run(["curl","-s","-m","20",url],capture_output=True,text=True)
        try: d=json.loads(p.stdout)
        except Exception: return None
        if not isinstance(d,list): return None
        if not d: break
        out+=d; cur=d[-1][0]+900000
        if len(d)<1500: break
    return [(c[0],float(c[1]),float(c[2]),float(c[3]),float(c[4])) for c in out]
cache={}
def get_k(coin,ts):
    if coin.endswith('USD') and not coin.endswith('USDT'): coin=coin[:-3]
    start=int(ts.timestamp()*1000)//900000*900000
    end=start+int((FILL_H/24+HOLD_D)*86400*1000)
    for sym in (coin+'USDT','1000'+coin+'USDT'):
        key=(sym,start)
        if key in cache: k=cache[key]
        else:
            k=klines(sym,start,min(end,int(time.time()*1000))); cache[key]=k
        if k: return sym,k
    return None,None
def wilson(w,n,z=1.96):
    if n==0: return (None,None)
    p=w/n; d=1+z*z/n; c=p+z*z/(2*n); a=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return ((c-a)/d,(c+a)/d)
def grade(call,k):
    side=call['side']; lo,hi=call['entry_lo'],call['entry_hi']; sl=call['sl']; t1=call['t1']
    ts_ms=int(call['ts'].timestamp()*1000)
    c0=[c for c in k if c[0]+900000>ts_ms]  # candles not fully before post
    if not c0: return 'ungradable','no_candles',None,None
    px=c0[0][1]
    ref=(lo+hi)/2
    if abs(px-ref)/ref>0.25: return 'ungradable','price_mismatch',None,None
    long=side=='long'
    if long and not (sl<lo and t1>hi): return 'ungradable','inconsistent_levels',None,None
    if (not long) and not (sl>hi and t1<lo): return 'ungradable','inconsistent_levels',None,None
    fill_px=hi if long else lo
    fill_deadline=ts_ms+FILL_H*3600000
    filled=None
    for i,c in enumerate(c0):
        if c[0]>fill_deadline: break
        touched = c[3]<=fill_px if long else c[2]>=fill_px
        # pre-fill invalidation (only counts if fill didn't happen in the same candle)
        if long: inval = c[2]>=t1 or c[3]<=sl
        else: inval = c[3]<=t1 or c[2]>=sl
        if touched: filled=i;break
        if inval: return 'cancelled','target_or_stop_before_fill',None,None
    if filled is None: return 'cancelled','never_filled_24h',None,None
    risk=abs(fill_px-sl); end=c0[filled][0]+HOLD_D*86400000
    for c in c0[filled:]:
        if c[0]>end: break
        hit_sl = c[3]<=sl if long else c[2]>=sl
        hit_t1 = c[2]>=t1 if long else c[3]<=t1
        if hit_sl: return 'loss','stop_first' if not hit_t1 else 'same_candle_stop_first',-1.0,c[0]
        if hit_t1: return 'win','t1_first',abs(t1-fill_px)/risk,c[0]
    last=c0[-1]; span=(last[0]-c0[filled][0])/86400000
    mtm=((last[4]-fill_px) if long else (fill_px-last[4]))/risk
    return ('open' if span<HOLD_D-0.1 else 'expired'),f'{span:.1f}d_held',mtm,None
def main():
    author,outdir=sys.argv[1],sys.argv[2]; files=sys.argv[3:]
    os.makedirs(outdir,exist_ok=True)
    posts={}
    for f in files:
        d=load(f)
        for p in d.get('data',[]): posts[p['id']]=p
    rows=[];seen=set()
    for p in sorted(posts.values(),key=lambda x:x['created_at']):
        ts=dt.datetime.fromisoformat(p['created_at'].replace('Z','+00:00'))
        url=p.get('url') or f"https://x.com/{author}/status/{p['id']}"
        sym,side,sec=parse(p['text'])
        base=dict(author=author,post_id=p['id'],url=url,ts_utc=p['created_at'])
        if not sym or not sec['entry'] or not sec['sl'] or not sec['tp']:
            rows.append({**base,'symbol':sym,'side':side,'status':'ungradable','reason':'no_levels_or_symbol'}); continue
        if side is None: # infer from levels
            side='long' if sec['sl'][0]<min(sec['entry']) else 'short'
        call=dict(ts=ts,side=side,entry_lo=min(sec['entry']),entry_hi=max(sec['entry']),sl=sec['sl'][0],t1=sec['tp'][0])
        key=(sym,side,call['entry_lo'],call['entry_hi'],call['sl'],call['t1'])
        if key in seen:
            rows.append({**base,'symbol':sym,'side':side,'status':'ungradable','reason':'duplicate'}); continue
        seen.add(key)
        s,k=get_k(sym,ts)
        if not k:
            rows.append({**base,'symbol':sym,'side':side,'status':'ungradable','reason':'no_binance_perp','entry_lo':call['entry_lo'],'entry_hi':call['entry_hi'],'sl':call['sl'],'t1':call['t1']}); continue
        st,why,r,_=grade(call,k)
        rows.append({**base,'symbol':s,'side':side,'entry_lo':call['entry_lo'],'entry_hi':call['entry_hi'],'sl':call['sl'],'t1':call['t1'],'status':st,'reason':why,'R':None if r is None else round(r,2)})
    cols=['author','post_id','url','ts_utc','symbol','side','entry_lo','entry_hi','sl','t1','status','reason','R']
    with open(f'{outdir}/{author}_calls.csv','w',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=cols,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    cnt={}
    for r in rows: cnt[r['status']]=cnt.get(r['status'],0)+1
    wins=cnt.get('win',0); losses=cnt.get('loss',0); n=wins+losses
    Rs=[r['R'] for r in rows if r['status'] in('win','loss')]
    lo,hi=wilson(wins,n)
    tss=[r['ts_utc'] for r in rows if r['status'] in('win','loss')]
    summ=dict(author=author,posts_read=len(posts),counts=cnt,graded_n=n,wins=wins,losses=losses,win_rate=None if n==0 else round(wins/n,3),wilson95=[None if lo is None else round(lo,3),None if hi is None else round(hi,3)],avg_R=None if not Rs else round(sum(Rs)/len(Rs),3),period=[min(tss),max(tss)] if tss else None,low_confidence=n<30,generated=dt.datetime.now(dt.timezone.utc).isoformat(timespec='minutes'))
    json.dump(summ,open(f'{outdir}/{author}_summary.json','w'),indent=1)
    print(json.dumps(summ,indent=1))
main()
