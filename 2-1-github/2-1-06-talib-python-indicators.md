# 2-1-06 · ta-lib-python: TA-Lib 파이썬 래퍼(RSI·SMA·EMA 등 200+ 지표)

- **출처 URL**: https://github.com/TA-Lib/ta-lib-python
- **인기 지표(읽은 날짜 포함)**: ★12,449 · Cython · 마지막 push 2026-11-28 · BSD-2-Clause (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산 도구 (단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
업계 표준 TA-Lib C 라이브러리의 파이썬 래퍼. RSI·SMA·EMA를 포함해 200개 넘는 지표와 캔들 패턴을 계산한다. 배열 전체를 한 번에 계산하거나, 봉이 올 때마다 이어서 갱신(streaming)할 수 있다. Numpy·Pandas·Polars와 함께 쓸 수 있다. 전략이 아니라 계산 도구.

## 정확한 규칙 / 수식
해당 없음(도구). README 기준: 200+ indicators(ADX, MACD, RSI, Stochastic, Bollinger Bands 등) + candlestick pattern recognition. Batch와 streaming을 모두 지원. 설치는 `pip install TA-Lib`(휠에 C 라이브러리 포함).

## 시간대 · 어울리는 코인
- 시간대: 전부(입력 OHLCV의 시간대)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 전부(OHLCV만 필요)

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구(보완)**. 지지를 찾고, 손절은 지지 아래 4시간 ATR 1배 이상으로 두는 규칙은 그대로 둔다. RSI·MA·EMA는 동점 깨기(타이브레이커)나 추세 필터로만 쓰고, 단독 진입 신호로 쓰지 않는다. 이 라이브러리는 그 보조 지표를 표준 방식으로 계산하는 데 쓰인다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — Binance klines(OHLCV)를 배열/DataFrame으로 넣으면 됨. 코드는 실행하지 않음.

## 위험 · 주의
성과 통계 없음(계산 라이브러리). 시스템 TA-Lib C 라이브러리 의존이 있을 수 있으나, README는 최근 휠이 C 라이브러리를 포함한다고 안내. 지표 값 자체는 진입 근거가 되지 않음.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*

추가 메모 (2026-11-30): 같은 라이브러리는 `OBV`, `AD`, `ADOSC` 등 거래량 지표도 제공한다. 우리 규칙에서는 지지 터치 확인용 필터로만 참고한다.
