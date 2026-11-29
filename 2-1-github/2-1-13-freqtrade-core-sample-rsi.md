# 2-1-13 · freqtrade: 암호화폐 자동매매 봇 코어(SampleStrategy RSI·TEMA, lookahead-analysis)

- **출처 URL**: https://github.com/freqtrade/freqtrade
- **인기 지표(읽은 날짜 포함)**: ★57,390 · Python · 마지막 push 2026-11-29 · GPL-3.0 (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산·시험 도구(lookahead-analysis). SampleStrategy의 RSI 진입은 참고만(단독 사용 금지)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
공식 오픈소스 암호화폐 자동매매 봇 코어. 템플릿 `freqtrade/templates/sample_strategy.py`의 SampleStrategy는 `ta.RSI`(기본 14), `ta.TEMA`(9), `qtpylib.bollinger_bands`(window=20, stds=2), `qtpylib.crossed_above()`로 기본 진입·청산 예를 보여 준다. EMA/SMA(3/5/10/21/50/100) 템플릿은 주석으로 들어 있다. 전략 모음은 이미 [2-1-07](2-1-07-freqtrade-strategies-rsi.md)에, 대형 전략 NFI는 [2-1-02](2-1-02-nfi-multi-condition-dip-buy.md)에 있고, 이 항목은 봇 코어와 룩어헤드 점검 도구에 초점을 둔다.

## 정확한 규칙 / 수식
SampleStrategy 기본값: 롱 진입은 RSI(14)가 `buy_rsi=30`(탐색 범위 1~50)을 상향 돌파하고 TEMA(9)가 볼린저 중단 이하이며 상승할 때. 롱 청산은 RSI(14)가 `sell_rsi=70`(탐색 범위 50~100)을 상향 돌파하고 TEMA가 중단 위에서 하락할 때. 숏은 `short_rsi=70`, `exit_short_rsi=30`. 내장 CLI `freqtrade lookahead-analysis`로 전략의 룩어헤드를 점검할 수 있다. 성과 숫자는 README에서 **확인 불가(unknown)**.

## 시간대 · 어울리는 코인
- 시간대: 전부(봇·전략에서 설정)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 암호화폐 OHLCV용. 우리 실험실이 이미 Freqtrade를 쓰므로 검증 파이프라인에 바로 연결할 수 있음

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구 + 충돌(샘플 전략)**. 지지가 먼저이며, 지지는 여러 날에 걸쳐 여러 번 버틴 자리만 인정한다. RSI·MA·EMA는 지지가 나온 뒤의 타이브레이커나 추세 필터로만 쓰고 단독 진입 신호로 쓰지 않는다. 알트 롱 전에는 비트코인 지지를 먼저 본다. 손절은 지지 아래(숏이면 위) 4시간 ATR 1배 이상을 정확한 숫자로 두고, 손절을 좁히지 말고 레버리지를 낮춘다. 손익 계산에 수수료는 넣지 않으며, 펀딩은 8시간당 절댓값이 0.1% 이상일 때만 언급한다. 코어와 `lookahead-analysis`는 그 규칙을 시험하는 도구로 쓸 수 있다. SampleStrategy의 RSI 30/70 단독 진입은 우리 규칙과 충돌하므로 채택하지 않는다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — Freqtrade가 Binance klines를 내려받아 백테스트·lookahead-analysis를 돌릴 수 있음. 코드는 실행하지 않음.

## 위험 · 주의
내장 지표 계산 자체는 인과적이나, 사용자 전략에서 상위 타임프레임(informative)을 `shift` 없이 병합하거나 전체 데이터프레임의 `min()`/`max()`를 쓰면 룩어헤드가 자주 생긴다. 백테스트 전에 `freqtrade lookahead-analysis`로 점검해야 한다. 성과 통계는 이 저장소 README에 없음.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
