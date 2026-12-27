# NAVER 기업분석 | 검색에서 벌어들인 돈이 AI 투자로 돌아오는 경로

**2026년 12월 24일 KRX 종가 158,500원 · 2026년 3분기 연결재무제표 기준**

네이버의 검색광고, 커머스, 결제, 콘텐츠와 기업용 AI 인프라를 살펴본다. 2026년 3분기 연결 매출은 3조 4,724억원, 영업이익은 4,513억원이다. 영업이익률은 전년 동기 18.2%에서 13.0%로 낮아졌다. [회사 실적 발표](https://navercorp.com/media/pressReleasesDetail?seq=10034879)

**확정 목표주가·투자의견: 보류.** 수정 모델은 2026년 말 현금·자본을 추정하고 LY 시장가와 AI 팩토리 사용료 시나리오를 반영한다. Base 219,721원은 공시되지 않은 계약과 추정에 민감한 연구용 계산값이다. 아래 수정 보고서가 이전 보고서와 기존 블로그 원고에 우선한다.

| 구성 | 내용 |
|---|---|
| [밸류에이션 수정 보고서](report/VALUATION_UPDATE.md) | 연말 자금·자본 브리지, LY 지분, AI 사용료, DCF·합성 RIM·PER |
| [산업·사업 분석 보고서](report/FINAL_REPORT.md) | 산업·사업 분석. 가격·평가 결과는 이전 가정이며 수정 보고서 우선 |
| [블로그 원고 초안](report/BLOG_DRAFT.txt) | 이전 가정 보관본. 수정 보고서의 수치를 반영하기 전 게시 금지 |
| [비교기업과 입력 가정](research/PEER_AND_ASSUMPTIONS.md) | 비교기업 선정·제외 이유. 가격·평가 결과는 수정 보고서 우선 |
| [공시 실제치와 출처](data/actuals_sources.csv) | 3분기 매출·현금흐름·지분과 주식 수 기준 |
| [수정 계산 코드](model/reconciled_valuation.py) | Python 표준 라이브러리로 현금 브리지·LY·시나리오·DCF·합성 RIM·PER 재계산 |
| [기존 계산 코드](model/valuation.py) | 이전 가정 보관본. 최신 판단에 사용하지 않음 |
| [자동 공시 감지 안내](research/AUTOMATION.md) | DART 키 설정, 로그의 범위, 한계 |
| [공시 갱신 기록](report/DISCLOSURE_UPDATE_LOG.md) | 감지된 공시 접수번호와 링크 |

실행: `python3 model/reconciled_valuation.py`. 검사: `python3 model/test_reconciled.py`. 금액은 십억원, 주당가치는 원이다. 2027년 이후 값은 회사의 공식 가이던스가 아니다. 합성 RIM과 DCF의 일치는 같은 현금흐름을 쓴 결과이므로 독립적인 검증이 아니다.

2026년 12월 27일 [실제 원격 실행](https://github.com/tobynn/naver-equity-research/actions/runs/52178183465)에서 DART 조회가 성공했고 최근 조회 기간에 새 실적 관련 공시가 없었다. workflow는 접수번호와 링크만 기록하며 재무제표, 전망이나 목표주가를 자동 변경하지 않는다.
