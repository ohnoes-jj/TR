# 2-1-20 · technical(freqtrade): Freqtrade 공식 보조 지표(EMA·DEMA·TEMA·Laguerre RSI)

- **출처 URL**: https://github.com/freqtrade/technical
- **인기 지표(읽은 날짜 포함)**: ★1,045 · Python · 마지막 push 2026-11-26 · GPL-3.0 (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 피보나치, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산 도구 (단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
Freqtrade DataFrame용 공식 보조 지표 패키지. `ema`, `dema`, `tema`, `zema`, `rma`, `sma`, `hull_moving_average`, `vwma`, `mmar`(matype="EMA"), `laguerre`(gamma=0.75, smooth=1), `RMI`(length=20, mom=5), `tv_wma`(length=9), `tv_hma`(length=9), `tv_trama`(length=99) 등을 제공한다. 피보나치 되돌림(기본 window 120), 일목, 리샘플·병합 유틸리티도 있다. 봇 코어 [2-1-13](2-1-13-freqtrade-core-sample-rsi.md)과 전략 모음 [2-1-07](2-1-07-freqtrade-strategies-rsi.md)을 보완하며, [2-1-06](2-1-06-talib-python-indicators.md)을 대체하지는 않는다. 전략이 아니라 계산 도구.

## 정확한 규칙 / 수식
해당 없음(도구). 위에 적은 함수·기본값이 문서/코드에 나온 호출 규격이다. 성과 숫자는 README에서 **확인 불가(unknown)**.

## 시간대 · 어울리는 코인
- 시간대: 전부(리샘플 유틸로 상위 봉 병합 가능)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: Freqtrade DataFrame(OHLCV)만 있으면 됨

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구(보완)**. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번 버틴 자리만 인정한다. RSI·MA·EMA는 지지가 나온 뒤의 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다. 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다. 이 패키지의 EMA·RSI류도 같은 방식으로만 쓴다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — Freqtrade/pandas DataFrame에 함수를 적용하면 됨. 코드는 실행하지 않음.

## 위험 · 주의
명시적 룩어헤드 경고(`technical/indicators/indicators.py`): `ema`/`dema`/`tema`/`zema`/`rma`/`sma`/`laguerre`는 인과적이다. 그러나 `ichimoku()`는 `chikou_span = dataframe["close"].shift(-displacement + 1)`로 미래 종가를 쓰고, `fibonacci_retracements(window=0)`은 전체 데이터프레임 최소·최대를 잡아 룩어헤드가 된다(window는 0보다 크게, 기본값 120). 상위 타임프레임 병합 때도 시프트를 확인해야 한다.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*

추가 메모 (2026-11-30, 피보나치): `fibonacci_retracements`의 임계값은 0.0, 0.236, 0.382, 0.5, 0.618, 0.786, 1.0이다. 코드 주석은 0.786을 `sqrt(F_n / F_{n+1})`로 적는다. 이 함수는 3점 확장 피보나치를 계산하지 않는다. 우리 규칙에서는 해당 봉 이전의 확정 창으로 계산한 되돌림이 지지와 겹칠 때만 합류 가점으로 참고한다. `window=0`은 룩어헤드라 쓰지 않는다.
