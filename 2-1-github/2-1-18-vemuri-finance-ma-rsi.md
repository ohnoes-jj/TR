# 2-1-18 · Finance(shashankvemuri): 파이썬 지표·백테스트(SMA 20/50, RSI 회귀)

- **출처 URL**: https://github.com/shashankvemuri/Finance
- **인기 지표(읽은 날짜 포함)**: ★4,417 · Python · 마지막 push 2026-09-12 · MIT (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: 이동평균, RSI, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산·시험 도구. moving_average·rsi_reversion은 진입 신호 참고만(단독 사용 금지)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
NumPy·pandas 기반 파이썬 지표·전략 연구·백테스트 툴킷. `moving_average`는 기본이 SMA(20)/SMA(50) 교차이고, `exponential=True`이면 EMA 20/50로 바뀐다. `rsi_reversion`은 RSI(14)가 30 이하일 때 들어가 중간선 50에서 나온다. README는 교육용이며 투자 자문이 아니라고 밝힌다.

## 정확한 규칙 / 수식
`moving_average(fast=20, slow=50, exponential=False)`: 빠른 선이 느린 선 위면 목표 노출 1. `rsi_reversion(window=14, lower=30, upper=70)`: `exit_level=50`에서 청산. README 예제 `backtest(prices['open'], prices['close'], targets, commission=0.001)`는 다음 봉 시가에 체결한다고 안내한다. 성과 숫자는 README에서 **확인 불가(unknown)**.

## 시간대 · 어울리는 코인
- 시간대: 전부(입력 시계열의 시간대)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: open/close 시계열만 있으면 됨. README 예제는 주식(야후 파이낸스) 일봉

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구 + 충돌(예제 전략)**. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번 버틴 자리만 인정한다. RSI·MA·EMA는 지지가 나온 뒤의 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다. 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다. SMA 20/50 교차와 RSI 30 이하 진입은 단독 신호로 채택하지 않는다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — open/close 시계열을 넣으면 됨. 코드는 실행하지 않음.

## 위험 · 주의
명시적 룩어헤드 주의: `signals.py`는 신호 봉 종가 시점의 목표 노출을 시프트 없이 돌려준다. 내장 `backtest()`는 다음 봉 시가에 체결하므로 안전하지만, 그 목표값을 외부 백테스터에 1봉 시프트 없이 넣으면 같은 봉 종가 룩어헤드가 생긴다. 마지막 push가 2026-09-12로 이 묶음 가운데 갱신이 가장 오래됐다. 검증된 우위는 없음.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
