# 2-1-15 · stock-indicators: .NET 기술지표 라이브러리(EMA·RSI)와 파이썬 래퍼

- **출처 URL**: https://github.com/facioquo/stock-indicators-dotnet
- **인기 지표(읽은 날짜 포함)**: ★1,259 · C# · 마지막 push 2026-11-28 · Apache-2.0 (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산 도구 (단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **2 / 5**

## 핵심 로직 (쉬운 말)
C# NuGet 패키지 `FacioQuo.Stock.Indicators`(옛 이름 `Skender.Stock.Indicators`). 주식·상품·외환·암호화폐 OHLCV를 받아 이동평균, RSI, 스토캐스틱, 파라볼릭 SAR 등을 계산한다. 계산 방식은 일괄(Series), 증분 버퍼(BufferList), 실시간 스트림(StreamHub) 세 가지다. 파이썬 래퍼는 [facioquo/stock-indicators-python](https://github.com/facioquo/stock-indicators-python)(★406 · Python · 마지막 push 2026-11-28 · Apache-2.0, 읽은 날짜 2026-11-30, api.github.com). 전략이 아니라 계산 도구.

## 정확한 규칙 / 수식
해당 없음(도구). README 스트리밍 예제: `ToEmaHub(20)`, `ToRsiHub(14)`. 파이썬 래퍼는 `pip install stock-indicators`이며 .NET SDK 8+가 필요하고, 예제는 `indicators.get_sma(quotes, 20)`이다.

## 시간대 · 어울리는 코인
- 시간대: 전부(입력 봉의 시간대)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: OHLCV만 있으면 됨. 다만 파이썬 래퍼도 .NET 런타임이 필요해 우선순위는 2-1-06·2-1-10이 더 높음

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구(참고)**. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번 버틴 자리만 인정한다. RSI·MA·EMA는 지지가 나온 뒤의 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다. 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다. 이 라이브러리가 낸 EMA·RSI 값도 같은 방식으로만 쓴다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — OHLCV를 라이브러리 입력 형식으로 바꾸면 됨. 코드는 실행하지 않음.

## 위험 · 주의
문서에 나온 EMA(20)·RSI(14)·SMA(20) 헬퍼 자체에 미래 시프트는 없다. 다만 아직 닫히지 않은 봉을 넣거나 호출 쪽에서 미래 바를 섞으면 룩어헤드가 생긴다. 파이썬 래퍼는 순수 파이썬이 아니고 .NET SDK 8+가 필요하다. 성과 통계 없음.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
