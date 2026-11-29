# 2-1-22 · ElliottWaveAnalyzer (drstevendev): 완성된 OHLC 차트의 엘리엇 모노웨이브 스캐너

- **출처 URL**: https://github.com/drstevendev/ElliottWaveAnalyzer
- **인기 지표(읽은 날짜 포함)**: ★209 · Python · 마지막 push 2024-06-05(2026년 커밋 없음) · 라이선스 확인 불가(unknown) (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: 엘리엇 파동, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산 도구 (단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **2 / 5**

## 핵심 로직 (쉬운 말)
요청한 `ff137/ElliottWaveAnalyzer`는 2026-11-30 api.github.com에서 404였다. 같은 이름의 실제 공개 저장소는 `drstevendev/ElliottWaveAnalyzer`다. 완성된 OHLC 차트에서 모노웨이브 조합을 많이 만들어 규칙(12345 충격파, Leading Triangle, ABC 조정)과 대조하는 오프라인 스캐너. 핵심 파라미터는 `skip`(이후 지역 고점·저점을 몇 개 건너뛸지)이며, 피벗 확정용 `right_bars`/`order`는 코드에 없다. `MonoWaveUp.find_end()`·`hi()`는 시작 인덱스 이후 배열을 앞으로 훑어 고점을 찾고, 다음 봉이 신고점을 못 만들면 그 고점을 반환한다(사실상 1봉 우측 확인). `skip>0`이면 그 뒤로 더 높은 고점을 이어서 찾는다. 예제 `example_12345_impulsive_wave.py`는 `WaveOptionsGenerator5(up_to=15)`로 차트 전체 조합을 시험한다. README는 `WaveAnalyzer`와 `WaveCycle`이 "Not working atm"이라고 적는다. 2026년 포크 `Raj1984/ElliottWaveAnalyzer`(별 2, 마지막 push 2026-08-27)는 파생작이라 별도 항목으로 올리지 않는다. Freqtrade 공식 연동은 없다.

## 정확한 규칙 / 수식
참고 구현: `MonoWaveUp`/`MonoWaveDown`(skip=N), `WavePattern`, `Impulse`/`LeadingDiagonal`/ABC 규칙 대조. 성과 숫자는 README에서 **확인 불가(unknown)**.

## 시간대 · 어울리는 코인
- 시간대: 전부(입력 OHLC의 시간대)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 고가·저가 배열만 있으면 됨. 예제 데이터에 BTC 일봉 CSV가 포함됨

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구(보완)**. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번(≥2터치) 버틴 자리만 인정한다. 파동 카운트는 지지가 나온 뒤의 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다(예: 확정된 5파 상승 뒤에 알트 롱을 건너뛰기). 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — klines의 고가·저가를 배열로 넣어 모노웨이브 탐색을 재현할 수 있음. 코드는 실행하지 않음.

## 위험 · 주의
명시적 룩어헤드 경고: 완성된 시계열을 한 번에 훑는 오프라인 스캐너라, 과거 웨이브 끝점이 새 봉이 오면 바뀔 수 있다(특히 `skip>0`). 실시간 필터로 쓰려면 끝점이 이미 1봉 이상 지난 확정 모노웨이브만 쓰고, 진행 중인 마지막 다리는 쓰지 말 것. 2026년 커밋은 없다.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
