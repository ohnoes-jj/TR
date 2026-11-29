# 선별: ATR / 변동성

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### Hedonist 시험: 켈트너 하단 반등
- 증거: 승률 34%·n=7,886·−0.16%
- 등급: B
- 판단: 80% 미달 [2-3-01]

### Hedonist 시험: 볼린저 하단 반등
- 증거: 승률 37%·n=6,733·−0.17%
- 등급: B
- 판단: 80% 미달 [2-3-01]

## 버린 것 / 코어 제외 (이유)
- ATR 밴드/손절 계열 TV 스크립트(blitz_algo Glow Ribbon, QuantVerge, PhenLabs): 통계 없음(미검증).
- ATR 손절 배수 자체(우리 1.0×)의 공개 비교 근거는 못 찾음 — 우리 grade.py 채점으로 직접 측정하는 편이 나음.

## 이 가족의 아이디어 파일
- [2-1-03 quant-trading(je-suis-tm): RSI 패턴·볼린저 W·파라볼릭SAR·MACD 백테스트 모음](../2-1-github/2-1-03-quant-trading-indicator-suite.md) — 우선순위 2
- [2-2-02 QuantVerge S/R Channels: 0~100점 지지/저항 구간 + 진입·손절·TP](../2-2-tradingview/2-2-02-quantverge-sr-channels.md) — 우선순위 5
- [2-2-03 Fibonacci Pullback and Reversal Zones (BullByte): ATR 스윙 + 피보 구간 + 캔들 확인](../2-2-tradingview/2-2-03-fib-pullback-reversal-zones.md) — 우선순위 3
- [2-2-06 Trendline Breaks with Multi Fibonacci Supertrend (FibonacciFlux)](../2-2-tradingview/2-2-06-trendline-breaks-multi-fib-supertrend.md) — 우선순위 1
- [2-2-08 Fair Value Gap Mitigation & Target Zones (PhenLabs): ATR로 거른 FVG + 진입/SL/TP1~3](../2-2-tradingview/2-2-08-fvg-mitigation-target-zones.md) — 우선순위 3
- [2-2-10 Strategy: HMA 50 + Supertrend Sniper (Gustav_Rex)](../2-2-tradingview/2-2-10-hma50-supertrend-sniper.md) — 우선순위 2
- [2-2-11 Multi-Timeframe Trend Ribbon & Pullback Signals (PhenLabs): 효율비율 '횡보 잠금'](../2-2-tradingview/2-2-11-mtf-trend-ribbon-pullback.md) — 우선순위 4
- [2-3-01 Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험](../2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) — 우선순위 5

## 공통점 (짧게)
ATR은 신호가 아니라 '손절/횡보 필터/구간 폭' 도구. 신호 단독 승률 근거는 공개 자료에 없음.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
