# 2-2-14 · Elliott Wave Oscillator (EWO): SMA 5와 SMA 35의 차이 오실레이터

- **출처 URL**: https://www.tradingview.com/script/k7Ch4BVk-Elliott-Wave-Oscillator-EWO/
- **인기 지표(읽은 날짜 포함)**: 부스트 936 · 댓글 0 · 지표 · 게시 2017-11-10 (읽은 날짜 2026-11-30)
- **방법 가족**: 엘리엇 파동, 이동평균
- **검증 등급**: C(미검증)
- **백테스트 우선순위**: **2 / 5**

## 핵심 로직 (쉬운 말)
작성자 skberry889의 오픈소스 스크립트. 페이지 설명은 한 줄이다: 빠른 이동평균은 5기간 SMA, 느린 이동평균은 35기간 SMA, EWO는 둘의 차이. 이름은 엘리엇이지만 실제로는 단기·장기 단순이동평균 차이다. Pine 버전과 라이선스는 페이지에서 **확인 불가(unknown)**. 2026년 업데이트 표시는 확인하지 못했다. 같은 개념의 더 인기 있는 스크립트(이번엔 등재하지 않음): [ElliotWave Oscillator [EWO] (LazyBear)](https://www.tradingview.com/script/uculwCTj-Indicator-ElliotWave-Oscillator-EWO/) 부스트 11,554·댓글 27, [Elliot Wave Oscillator (koryu)](https://www.tradingview.com/script/VNJP71tP-Elliot-Wave-Oscillator/) 부스트 16,626·댓글 50 (같은 날 스크립트 페이지에서 읽음).

## 정확한 규칙 / 수식
EWO = SMA(close, 5) − SMA(close, 35). 소스는 설명상 close. 성과 통계는 HTML에서 **확인 불가(unknown)**.

## 시간대 · 어울리는 코인
- 시간대: 미표기
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 미표기(종가만 있으면 계산 가능)

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**보완(필터만)**. EWO는 파동 카운트가 아니라 SMA 차이이므로, 지지가 나온 뒤의 모멘텀 필터·타이브레이커로만 쓴다. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번(≥2터치) 버틴 자리만 인정한다. 단독 진입 신호로 쓰지 않는다. 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — Freqtrade/TA-Lib의 `SMA` 5와 35 차이로 재현 가능. 코드는 실행하지 않음.

## 위험 · 주의
봉 마감 기준으로는 인과적이다(닫힌 봉의 값이 다시 바뀌지 않음). 진행 중인 봉에서는 마감 전 값이 변할 수 있다. 이름과 달리 웨이브를 세지 않으므로, 파동 확정 도구로 오해하지 말 것.

---
*작성: 2026-11-30 · 숫자는 출처(스크립트 페이지)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
