# 2-1-01 · smart-money-concepts: 스윙·유동성 풀·BOS/CHoCH 라이브러리

- **출처 URL**: https://github.com/joshyattridge/smart-money-concepts
- **인기 지표(읽은 날짜 포함)**: ★2,277 · 마지막 push 2026-04-03 · MIT · (읽은 날짜 2026-11-28, api.github.com)
- **방법 가족**: 지지·저항 / 시장구조(유동성·BOS·FVG)
- **검증 등급**: B-없음(성과 통계 없음 → 아이디어 출처로만 유지)
- **백테스트 우선순위**: **5 / 5**

## 핵심 로직 (쉬운 말)
스윙 고점/저점(앞뒤 N봉 중 최고/최저)을 찾고, '작은 범위(기본 1%) 안에 고점이 여러 개 / 저점이 여러 개 모인 자리'를 유동성 풀로 표시. 가격이 그 풀을 훑고 지나갔는지(Swept)도 기록. 스윙이 깨지면 BOS/CHoCH(추세 유지/전환) 표시.

## 정확한 규칙 / 수식
swing_highs_lows(ohlc, swing_length=50): 고점=앞뒤 swing_length봉 중 최고. liquidity(ohlc, swing, range_percent=0.01): 서로 range_percent 이내인 스윙 고점(또는 저점) ≥2개 묶음 → Level, End(마지막 터치), Swept(훑은 봉). bos_choch(..., close_break=True): 종가 기준 돌파. ob(...): 주문블록 Top/Bottom + 거래량 비율.

## 시간대 · 어울리는 코인
- 시간대: 15m~1d (swing_length로 조절; 우리는 4h swing_length=3 사용)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: BTC·ETH·HYPE·ZEC 등 전부 (OHLCV만 필요)

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**보완(complements)**. '≥2회 터치' 아이디어가 우리 규칙(터치≥2·서로 다른 날 ≥2)과 같은 뿌리. 차이점: ① 묶는 폭이 %(1%)이고 우리는 ATR×0.5 → 변동성 큰 PUMP·TRUMP에는 ATR 방식이 더 적절, ② 'Swept(훑고 되돌림)' 정보는 우리 규칙에 없음 → 손절 헌팅 직후 반등(ZEC 11-27 교훈)을 설명하는 후보 신호, ③ OB는 거래량 가중이라 우리와 다름(중복 아님, 별도 시험).

## Binance 15m/1h/4h klines로 시험 가능?
예 — Binance 15m/1h/4h klines(OHLCV)만으로 가능. 과거 구간에 풀을 계산 → 이후 N봉 안에 반등/이탈 비율 측정.

## 위험 · 주의
저장소에 승률·수익 통계 **없음**(README는 함수 설명뿐, 면책 문구). 스윙은 확정까지 N봉 지연(미래 N봉 필요) → 백테스트 때 look-ahead 주의. 마지막 업데이트 2026-04(약 8개월 전).

---
*작성: 2026-11-28 · 숫자는 출처에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
