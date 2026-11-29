# 2-1-21 · pandas-ta-classic: pandas-ta 계승 지표 라이브러리(EMA·SMA·RSI 250+)

- **출처 URL**: https://github.com/xgboosted/pandas-ta-classic
- **인기 지표(읽은 날짜 포함)**: ★494 · Python · 마지막 push 2026-11-27 · MIT (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산 도구 (단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
지금은 GitHub에서 열리지 않는 `twopirllc/pandas-ta`를 커뮤니티가 이어 받은 유지보수 판. C 확장 빌드 없이 pandas DataFrame에서 250개 넘는 지표를 계산하며 Freqtrade와도 쓰기 쉽다. `ema`, `dema`, `tema`, `zlma`, `t3`, `rma`, `sma`, `wma`, `hma`, `kama`, `vwma`, `alma`, `jma`, `vidya`, `mmar`, `rsi`(14), `rsx`, `lrsi`, `stochrsi` 등을 제공한다. 전략이 아니라 계산 도구.

## 정확한 규칙 / 수식
해당 없음(도구). 사용 예: `df.ta.ema(length=20)`, `df.ta.rsi()`. 성과 숫자는 README에서 **확인 불가(unknown)**.

## 시간대 · 어울리는 코인
- 시간대: 전부(입력 OHLCV의 시간대)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: pandas DataFrame만 있으면 됨

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구(보완)**. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번 버틴 자리만 인정한다. RSI·MA·EMA는 지지가 나온 뒤의 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다. 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다. 이 라이브러리의 EMA·RSI 값도 같은 방식으로만 쓴다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — klines를 DataFrame으로 넣어 `df.ta`를 호출하면 됨. 코드는 실행하지 않음.

## 위험 · 주의
명시적 룩어헤드 경고: 핵심 `ema`/`sma`/`rsi`는 인과적이다. 다른 헬퍼는 `lookahead=False`를 넘기지 않으면 룩어헤드가 생길 수 있다. 특히 `dpo.py`는 `centered=True`일 때 `dpo.shift(-t)`로 미래 종가를 쓰고, `ichimoku.py`는 `chikou_span = close.shift(-kijun)`을 쓴다. MA·RSI가 아닌 헬퍼를 쓸 때는 반드시 `lookahead=False`를 확인한다.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
