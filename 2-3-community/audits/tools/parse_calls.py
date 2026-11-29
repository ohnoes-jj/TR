import re,json,sys
sys.path.insert(0,'/workspace/T/2/_work')
from xload import load
NUM=r'\d[\d,]*\.?\d*'
def nums(s):
    out=[]
    for m in re.finditer(NUM,s):
        t=m.group(0).replace(',','').rstrip('.')
        try: out.append(float(t))
        except: pass
    return out
def clean_idx(s):
    s=re.sub(r'(?m)(?<![\d.])\b\d\s*\)\s*','',s)
    s=re.sub(r'\bTP\s*\d\b|\bTarget\s*\d\b|\bT\d\b','',s,flags=re.I)
    s=re.sub(r'\d+\s*[xX×]\b','',s)  # leverage like 20x
    s=re.sub(r'\b\d+\s*%','',s)
    return s
def parse(text):
    t=re.sub(r'https?://\S+','',text); t=t.replace('#',' ')
    t=t.replace('\u2013','-').replace('\u2014','-')
    # symbol
    sym=None
    m=re.search(r'\b([A-Z][A-Z0-9]{1,9})\s*/\s*USDT',t,re.I) or re.search(r'\b([A-Z][A-Z0-9]{1,9})USDT\b',t) or re.search(r'\$([A-Z][A-Z0-9]{1,9})\b',t) or re.search(r'text',t)
    if m and m.re.pattern!='text': sym=m.group(1).upper()
    if not sym:
        m=re.search(r'\b(BTC|ETH|SOL|HYPE|ZEC|UNI|XAU|XRP|DOGE|BNB|LINK|AVAX)\b',t)
        sym=m.group(1) if m else None
    if sym=='XAU': sym='XAUUSD'
    side=None
    up=t.upper()
    if re.search(r'\bSHORT\b|\bSELL\b',up): side='short'
    if re.search(r'\bLONG\b|\bBUY\b',up): side = 'long' if side is None else None  # ambiguous
    if side is None and re.search(r'\bSHORT\b|\bSELL\b',up) and not re.search(r'\bLONG\b|\bBUY\b',up): side='short'
    # labelled sections
    lab=re.compile(r'(entry|entries|\bE\b|sl\b|stop[\s-]*loss|stop|tp\b|targets?|take[\s-]*profit|profit|leverage|lev)\s*[:=\-]?',re.I)
    parts=[(m.start(),m.end(),m.group(1).lower()) for m in lab.finditer(t)]
    sec={'entry':[],'sl':[],'tp':[]}
    for i,(s,e,l) in enumerate(parts):
        end=parts[i+1][0] if i+1<len(parts) else len(t)
        chunk=clean_idx(t[e:end])
        n=nums(chunk)
        if l in('entry','entries','e'): sec['entry']+=n
        elif l.startswith('sl') or l.startswith('stop'): sec['sl']+=n[:1] if not sec['sl'] else []
        elif l.startswith('tp') or l.startswith('target') or l.startswith('take') or l=='profit': sec['tp']+=n
    ent=sec['entry']
    if ent:
        ref=sorted(ent)[len(ent)//2]
        sec['tp']=[x for x in sec['tp'] if abs(x-ref)/ref<0.6]
        sec['sl']=[x for x in sec['sl'] if abs(x-ref)/ref<0.6]
        sec['entry']=[x for x in ent if abs(x-ref)/ref<0.3]
    if re.search(r'\b(hit|closed|achieved|booked|running|result)\b',t,re.I) and not sec['entry']: sym=None
    return sym,side,sec
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=load(f)
        for p in d.get('data',[]):
            print(p['created_at'][:16],parse(p['text']),'|',p['text'][:60].replace('\n',' '))
