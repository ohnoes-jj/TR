# 2-1-19 · nautilus_trader: Rust 네이티브 거래 엔진과 EMACross 예제

- **출처 URL**: https://github.com/nautechsystems/nautilus_trader
- **인기 지표(읽은 날짜 포함)**: ★31,910 · Rust · 마지막 push 2026-11-29 · LGPL-3.0 (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산·시험 도구. EMACross는 추세 필터 참고(단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
프로덕션을 겨냥한 Rust 네이티브 결정론적 이벤트 기반 거래 엔진. 파이썬 바인딩은 PyO3다. 스트리밍 지표로 ExponentialMovingAverage, DoubleExponentialMovingAverage, WilderMovingAverage, SimpleMovingAverage, HullMovingAverage, WeightedMovingAverage, AdaptiveMovingAverage, RelativeStrengthIndex를 제공한다. 튜토리얼 `docs/tutorials/ema_cross.py`의 EMACross가 대표 예제다. [2-1-05](2-1-05-vectorbt-sweep-engines.md)·[2-1-08](2-1-08-backtrader-sma-crossover.md) 계열의 고성능 대안 엔진이다.

## 정확한 규칙 / 수식
튜토리얼 `EMACross`: `fast_ema_period=10`, `slow_ema_period=20`. `indicators_initialized()`가 참이 될 때까지는 주문을 내지 않는다. 빠른 EMA가 느린 EMA 이상이면 롱, 미만이면 숏하는 교차 예제. 성과 숫자는 README에서 **확인 불가(unknown)**.

## 시간대 · 어울리는 코인
- 시간대: 전부(틱·바 설정에 따름)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: OHLCV/바 데이터만 있으면 됨. 빌드·연동은 무거운 편

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구 + 충돌(예제 전략)**. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번 버틴 자리만 인정한다. RSI·MA·EMA는 지지가 나온 뒤의 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다. 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다. 튜토리얼 EMA 10/20 교차는 단독 진입 신호로 쓰지 않고 추세 필터 참고만 한다.

## Binance 15m/1h/4h klines로 시험 가능?
부분 — 바/커스텀 로더로 klines를 넣을 수 있다(거래소 어댑터 세부는 문서를 확인). 코드는 실행하지 않음.

## 위험 · 주의
봉 단위 스트리밍과 `initialized` 웜업 가드로 인과적으로 설계돼 있다. 사용자가 멀티 타임프레임 바를 맞출 때 상위 봉이 닫히기 전에 그 값을 읽으면 룩어헤드가 생긴다. EMA 10/20 교차 단독 진입은 우리 규칙과 충돌한다. Rust 빌드와 LGPL-3.0 조건을 확인해야 한다.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
