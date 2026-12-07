# 기여 안내

이 레포에 기여하는 길은 둘이다.

1. **위키 내용**: 회의 결정, 채팅으로 정한 내용, 기획서 갱신, 점검 판정. 스킬로 넣는다.
2. **레포 자체**: 규칙, 문서, 스킬, 스크립트, 워크플로. 직접 고쳐 PR을 연다.

## 위키 내용

`raw/`, `wiki/`, `proposal/`은 손으로 고치지 않는다. 설치와 명령은 [사용 안내](GUIDE.md)에 있다.

| 하려는 일 | 방법 |
| --- | --- |
| 회의록, 노션 페이지, STT 요약, 채팅으로 정한 내용 넣기 | ingest ([ingest 규칙](procedures/ingest.md)) |
| 기획서 바꾸기 | ingest로 결정을 넣고 merge한 뒤 proposal ([기획서 규칙](procedures/proposal.md)) |
| 위키의 결정이 틀렸거나 바뀜 | 바뀐 내용을 ingest로 넣는다. 새 결정이 옛 결정을 대체한다 |
| 점검 이슈(`wiki-check`)의 항목 처리 | 고칠 내용은 ingest, 문제가 아니면 doctor로 판정 기록 ([위키 점검 규칙](procedures/doctor.md)) |
| 위키와 코드·Figma가 다름 | 자동으로 맞추지 않는다 ([진실의 기준](AGENTS.md#진실의-기준)) |

- 스킬이 만든 PR은 실행한 사람이 내용을 확인하고 merge한다. 다른 팀원의 승인은 기다리지 않는다([승인 구조](docs/ingest.md#승인-구조)).
- ingest와 기획서 PR이 열리면 디스코드로 알린다. 다른 팀원도 의견을 남기거나 merge할 수 있다.

## 레포 자체

[문서 고치기](AGENTS.md#문서-고치기)와 [문서 관리 규칙](.claude/rules/docs.md)을 따른다. 내용별로 둘 파일은 [내용별 위치](.claude/rules/docs.md#내용별-위치)에 있다.

- 규칙을 바꾸면 그 이유를 `docs/`의 해당 설계 문서에 같은 PR로 적는다.
- 생성 파일(`wiki/domains/`, `index.md`, `log.md`, `action-items.md`)은 고치지 않는다. merge 뒤 CI가 다시 만든다([생성 파일](docs/ci.md#생성-파일)).
- `scripts/check.py`, `generate.py`, `report.py`는 [`docs/ci.md`](docs/ci.md)가 사양이다. 동작을 바꾸면 그 절도 같은 PR에서 고친다.
- 남은 일과 팀 확인 항목은 [로드맵](docs/roadmap.md)에 있다.

**스크립트를 고쳤을 때 로컬 검사**

PR의 형식 검사(`check.yml`)와 같은 명령이다. Python이 필요하다. 문서만 고치면 PR의 검사 결과만 봐도 된다.

```bash
pip install -r scripts/requirements.txt
python -m unittest discover -s scripts/tests
python scripts/check.py --base origin/main
python scripts/generate.py --dry-run
```

## PR

- main에는 PR로만 merge한다. 형식 검사가 통과해야 하고, 승인은 필요 없다([main 보호](docs/ci.md#main-보호)).
- 브랜치 이름은 자유다. 단 `ingest/`, `proposal/`, `doctor/`는 스킬이 쓰는 이름이라 쓰지 않는다. `ingest/`·`proposal/` 브랜치는 디스코드 알림도 간다.
- 커밋 메시지는 무엇을 바꿨는지 한국어 한 줄로 쓴다. 예: `서버 레포 주소를 team-gguk/gguk-node로 바꿈`
- 한 PR에는 한 가지 변경만 담는다. 그 변경을 설명하는 문서 수정은 같은 PR에 넣는다.
