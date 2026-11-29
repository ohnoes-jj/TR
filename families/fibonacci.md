# 선별: 피보나치

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### Hedonist 시험: 0.618 골든포켓 롱
- 증거: 승률 33% · n=2,354 · −0.19%/거래 · 무작위 진입(−0.19%)과 동일, 24h placebo −0.21%, 테스트 구간 −0.35%, t=−4.09 · 일부 '근사' 구현
- 등급: B
- 판단: 80% 미달, 단독 사용은 비용 후 손실. 합류(confluence) 보조로만 가치 [2-3-01]

## 버린 것 / 코어 제외 (이유)
- RicardoSantos ZigZag PA(2-2-04): 작성자가 리페인트·곡선맞춤을 직접 경고 → 승률 무의미.
- BullByte Fib Pullback(2-2-03), NGQ Fibonacci Impulse, MohamedYAbdelaziz Fibonacci+RSI: 읽을 수 있는 통계 없음(미검증).
- FibonacciFlux(2-2-06) 'PF 1.924·승률 35%+' 주장: 자산·기간이 '[Specify…]' 공란 → 검증 불가.

## 이 가족의 아이디어 파일
- [2-2-03 Fibonacci Pullback and Reversal Zones (BullByte): ATR 스윙 + 피보 구간 + 캔들 확인](../2-2-tradingview/2-2-03-fib-pullback-reversal-zones.md) — 우선순위 3
- [2-2-04 [STRATEGY][RS] ZigZag PA Strategy V4.1 (RicardoSantos): 지그재그 + 피보 범위 전략](../2-2-tradingview/2-2-04-zigzag-pa-fib-strategy.md) — 우선순위 1
- [2-2-06 Trendline Breaks with Multi Fibonacci Supertrend (FibonacciFlux)](../2-2-tradingview/2-2-06-trendline-breaks-multi-fib-supertrend.md) — 우선순위 1
- [2-3-01 Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험](../2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) — 우선순위 5

## 공통점 (짧게)
피보 단독 신호는 무작위 진입과 구분되지 않음. 지지·스윙 구조와 겹칠 때만 시험할 가치.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
