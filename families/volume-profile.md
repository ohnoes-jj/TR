# 선별: 거래량 / 볼륨프로파일

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### Hedonist 시험: 거래량 급증 돌파
- 증거: 승률 35%·n=5,372·−0.21%
- 등급: B
- 판단: 80% 미달 [2-3-01]

### Hedonist 시험: VWAP 바운스(일중)
- 증거: 승률 36%·n=6,696·−0.21%
- 등급: B
- 판단: 80% 미달 [2-3-01]

## 버린 것 / 코어 제외 (이유)
- MarkitTick Value Area Trail(2-2-09), Jan80Kenneth LVN Zones, blitz_algo GlowVwap: 통계 없음(미검증).

## 이 가족의 아이디어 파일
- [2-2-05 Price and Volume Breakout Buy Strategy (TradeDots): 가격+거래량 동시 돌파](../2-2-tradingview/2-2-05-price-volume-breakout.md) — 우선순위 3
- [2-2-09 Value Area Trail (MarkitTick): 거래량 가치영역 경계를 따라가는 추적선](../2-2-tradingview/2-2-09-value-area-trail.md) — 우선순위 3
- [2-2-15 Volume Profile / Fixed Range: TradingView 내장 고정 구간 거래량 프로파일](../2-2-tradingview/2-2-15-volume-profile-fixed-range.md) — 우선순위 3. 전체 구간·Visible Range POC/VAH/VAL은 룩어헤드. 과거 봉 롤링 창만 사용할 것.
- [2-1-06 ta-lib-python: TA-Lib 파이썬 래퍼(RSI·SMA·EMA 등 200+ 지표)](../2-1-github/2-1-06-talib-python-indicators.md) — 우선순위 3 · 계산 도구. `OBV`·`AD`·`ADOSC`는 지지 터치 확인용 필터로만.
- [2-1-07 freqtrade-strategies: Freqtrade 공식 전략 모음(RSI·이평 진입/청산·하이퍼옵트 템플릿)](../2-1-github/2-1-07-freqtrade-strategies-rsi.md) — 우선순위 2 · 진입 신호 참고만. 롤링 거래량 평균·volume_ratio·OBV 확인 예가 있음. 검토한 파일에서 롤링 VWAP는 확인하지 못함.

## 공통점 (짧게)
거래량 신호의 공개 검증은 얕음. 우리에게 없는 '합의 가격대' 정보로 합류 가점 실험 정도.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
