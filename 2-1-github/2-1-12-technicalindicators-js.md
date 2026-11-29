# 2-1-12 · technicalindicators: TypeScript/JavaScript 실시간 지표(EMA·SMA·RSI)

- **출처 URL**: https://github.com/anandanand84/technicalindicators
- **인기 지표(읽은 날짜 포함)**: ★2,452 · JavaScript · 마지막 push 2022-11-03 · MIT (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산 도구 (단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **2 / 5**

## 핵심 로직 (쉬운 말)
TypeScript로 작성된 자바스크립트 기술지표 라이브러리. Node.js와 브라우저에서 SMA·EMA·RSI 등을 계산하고, 값이 들어올 때마다 `nextValue`로 이어서 갱신할 수 있다. README 'Available Indicators'에 RSI, SMA, EMA, StochRSI, WEMA 등이 나열돼 있다. 전략이 아니라 계산 도구.

## 정확한 규칙 / 수식
해당 없음(도구). README 예제: `sma({period: 5, values: [...], reversedInput: true})` 또는 `SMA.calculate(...)`, 스트리밍은 `new SMA({period, values: []}).nextValue(price)`. 패턴 인식은 v3.0에서 제거되어, 필요하면 v2.0을 쓰라고 안내.

## 시간대 · 어울리는 코인
- 시간대: 전부
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: OHLCV/가격 배열만 있으면 됨. 다만 우리 실험실은 파이썬이라 우선순위는 2-1-06·2-1-10이 더 높음

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구(참고)**. 브라우저·Node 쪽에서 RSI·EMA·SMA를 계산할 때의 대안. 이 지표는 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다. 손절은 지지 아래 4시간 ATR 1배 이상.

## Binance 15m/1h/4h klines로 시험 가능?
예 — 종가/OHLC 배열을 넣으면 됨. 코드는 실행하지 않음.

## 위험 · 주의
마지막 push가 2022-11-03로 4년 가까이 갱신이 없다. 성과 통계 없음. 파이썬 실험실에는 직접 필요도가 낮음.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
