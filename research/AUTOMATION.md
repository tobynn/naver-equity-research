# 공시 감지 설정

`.github/workflows/disclosure-watch.yml`은 평일 오전 8시 20분 한국시간에 DART 실적 관련 공시를 확인하도록 예약되어 있다. GitHub 예약은 지연될 수 있다. 저장소 Settings → Secrets and variables → Actions에서 `DART_API_KEY`라는 이름으로 Open DART 키를 등록한다. 다른 저장소의 repository secret은 자동 공유되지 않는다. 직접 Actions에서 `DART earnings disclosure watch`의 `Run workflow`를 실행해 `Detect new earnings disclosures` 단계와 오류를 확인한다.

키가 없으면 경고를 남기고 조회를 건너뛴다. **workflow 전체가 성공으로 표시돼도 감지 단계가 건너뛰어졌으면 조회된 것이 아니다.** 초기 검색 범위는 최근 21일이며 과거 공시의 완전한 목록이 아니다. 접수번호와 제목, 제출자, DART 링크만 기록한다. 잠정실적이나 정정공시가 있는 경우 원문과 확정 보고서를 대조한 뒤 분석자가 실적·모델·의견을 따로 수정한다.

2026년 12월 27일 최초 원격 실행에서 설정 확인 단계는 성공했지만 `Detect new earnings disclosures` 단계는 건너뛰어졌다. 이 workflow에서는 `DART_API_KEY`가 비어 있을 때 해당 단계가 건너뛰어지므로 조회가 이뤄지지 않았다. [실행 결과](https://github.com/tobynn/naver-equity-research/actions/runs/52176922426)에서 확인할 수 있다. 저장소에 키를 등록한 뒤 수동 실행하고 조회 단계가 성공했는지 확인해야 한다. API 키를 코드, 공시 URL 또는 로그에 남기지 않는다. 로컬 구조 점검: `python3 scripts/validate_disclosure_watch.py`.
