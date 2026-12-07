<h1 align="center">gguk-wiki</h1>

<p align="center"><b>회의에서 정한 것을 LLM이 위키로, 위키가 기획서로.</b></p>

<p align="center">회의록을 넣으면 결정이 되고, 결정이 바뀌면 기획서가 따라온다.<br>기획자, 디자이너, 서버, Android, iOS가 같은 결정을 읽는다.</p>

<div align="center">

[![형식 검사](https://github.com/team-gguk/gguk-wiki/actions/workflows/check.yml/badge.svg)](https://github.com/team-gguk/gguk-wiki/actions/workflows/check.yml) [![Claude Code](https://img.shields.io/badge/Claude%20Code%20plugin-D97757?logo=claude&logoColor=white)](GUIDE.md#claude-code) [![Codex](https://img.shields.io/badge/Codex%20skill-000000)](GUIDE.md#codex와-pi) [![Pi](https://img.shields.io/badge/Pi%20skill-555555)](GUIDE.md#codex와-pi)

</div>

<p align="center"><a href="GUIDE.md"><b>시작하기 →</b></a></p>

<p align="center">
  <img src="assets/hero.png" width="1000" alt="코드 레포의 터미널에서 /gguk-wiki:ask로 묻고 위키 결정과 회의록을 출처로 단 답을 받는 장면과, 17차 회의 ingest PR 카드">
</p>

결정은 회의록, 노션, 채팅에 흩어지고, 기획서와 Figma와 각 플랫폼 코드는 서로 다른 시점의 결정을 따른다. "그거 지난번에 바뀌지 않았어?"를 확인하려면 회의록을 다시 뒤져야 한다.

gguk-wiki는 원본을 넣으면 LLM이 결정 단위로 나눠 PR로 올리고, 질문하면 위키와 코드 레포를 함께 읽어 출처를 붙여 답하고, 바뀐 결정으로 공용 기획서를 갱신한다. 팀원은 각자 PC의 Claude Code, Codex, Pi에서 쓰고, 따로 운영하는 서버는 없다.

<p align="center">
  <img src="assets/flow.png" width="1000" alt="원본이 ingest로 위키가 되고, 위키가 proposal로 기획서, 디자인, 각 플랫폼 구현으로 이어지는 흐름. 계약 결정은 서버 API 명세를 거쳐 구현으로 가고, ask는 위키와 코드 레포를 함께 읽고, doctor는 점검 이슈를 연다">
</p>

## 회의록을 넣으면 결정이 된다

회의록 파일, 노션 페이지, STT 요약, 채팅을 넣으면 원본은 `raw/`에 그대로 남기고, 결정·미결 사항·액션 아이템으로 나눠 PR을 만든다. 기존 결정과 겹치거나 바꾸는 결정은 찾아서 대체 관계로 잇는다.

```text
/gguk-wiki:ingest https://www.notion.so/...17차-회의
```

넣는 사람이 PR 전에 결정을 빠뜨리거나 지어내지 않았는지 확인하고 merge한다. 예: [17차 회의 ingest](https://github.com/team-gguk/gguk-wiki/pull/33)는 결정 3건(그중 1건은 옛 결정 대체), 미결 해소 2건과 추가 1건, 액션 아이템 6건이 되었다.

## 위키와 코드를 함께 묻는다

정책과 의도는 위키에서, 실제 동작은 코드 레포의 default 브랜치에서 읽는다. 답에는 위키 결정, 원본, 코드 경로와 커밋을 출처로 붙이고, 위키와 코드가 다르면 불일치로 표시한다.

```text
/gguk-wiki:ask 로그인 안 하고도 개인방을 쓸 수 있어?
```

> 쓸 수 있다. 로그인 화면에서 건너뛰면 비회원으로 개인방을 만들고 활동할 수 있고, 공동방 만들기 같은 기능은 로그인을 요구한다.
>
> 출처: [`wiki/decisions/2026-12-01-로그인-없이-개인방-이용.md`](wiki/decisions/2026-12-01-로그인-없이-개인방-이용.md) (2026-12-01, 원본 [`raw/meetings/2026-12-01-17차-회의.md`](raw/meetings/2026-12-01-17차-회의.md))

## 결정이 바뀌면 기획서가 따라온다

기획서는 손으로 고치지 않는다. 지난 기획서 뒤로 바뀐 결정과 미결을 찾아 항목별 개정 등급을 제안하고, 확인을 받아 갱신 PR을 만든다. 버전마다 바뀐 내용은 개정 기록에 남고, merge되면 `proposal-v1.2.0` 같은 버전 태그가 붙는다.

```text
/gguk-wiki:proposal
```

## 위키가 낡은 곳을 스스로 찾는다

오래된 주장, 서로 맞지 않는 결정, 원본과 다른 근거를 찾아 점검 이슈를 연다. 매주 월요일 자동으로도 돈다. 고칠 내용은 ingest로 넣고, 문제가 아닌 항목은 판정을 기록해 다음 점검에서 다시 나오지 않게 한다. 예: [주간 위키 검증](https://github.com/team-gguk/gguk-wiki/issues/55)

```text
/gguk-wiki:doctor
```

## 어떻게 만들었나

| 원칙 | 자세히 |
| --- | --- |
| 원본은 넣은 뒤 고치거나 지우지 않는다. 위키의 모든 결정은 원본을 가리킨다 | [위키 구조](AGENTS.md#위키-구조) |
| 결정 1건이 파일 1개다. 결정을 바꾸면 고치지 않고 새 결정이 옛 결정을 대체한다 | [결정 문서](docs/data-model.md#결정-문서) |
| 정책은 최신 결정, 화면은 Figma, 계약은 API 명세, 동작은 코드가 기준이다. 서로 다르면 자동으로 맞추지 않는다 | [진실의 기준](AGENTS.md#진실의-기준) |
| 규칙은 스킬에 적지 않고 부를 때마다 위키에서 읽어 주입한다. 규칙이 바뀌어도 다시 설치하지 않는다 | [규칙 주입](docs/plugin.md#규칙-주입) |
| 목차와 도메인별 목록은 CI가 만든다. PR마다 형식을 검사한다 | [CI와 레포 보호](docs/ci.md) |
| 공개 레포라 넣기 전에 개인정보와 비밀값을 거른다 | [공개 범위](docs/public-scope.md) |

설계를 정한 이유는 [설계 문서](docs/README.md)에 있다.

## 시작하기

GGUK 팀원용이다. 위키와 코드 레포를 한 폴더에 받고, 쓰는 도구에 스킬을 설치한다.

```bash
git clone https://github.com/team-gguk/gguk-wiki.git ~/gguk/gguk-wiki
~/gguk/gguk-wiki/scripts/setup-workspace.sh
```

- [사용 안내](GUIDE.md): 작업 공간 준비, Claude Code·Codex·Pi 설치, 명령
- [자주 묻는 것](FAQ.md): pull, 플러그인 업데이트, 노션 MCP 등

## 레포 구성

<details>
<summary>폴더와 파일별 내용</summary>

| 위치 | 내용 |
| --- | --- |
| [`raw/`](raw/) | 원본 자료(회의록, 이관 기준선 기획서, 채팅). 넣은 뒤 고치지 않는다 |
| [`wiki/`](wiki/) | 결정, 액션 아이템, 미결 사항, 용어집, 위키 점검 판정 기록. 도메인 페이지와 목차는 CI가 만든다 |
| [`proposal/`](proposal/) | 위키에서 뽑은 공용 기획서, 근거 대응표, 개정 기록. proposal 스킬로만 고친다 |
| [`AGENTS.md`](AGENTS.md) | LLM이 따르는 공통 규칙 |
| [`procedures/`](procedures/) | 스킬별 규칙: [ingest](procedures/ingest.md), [ask](procedures/ask.md), [proposal](procedures/proposal.md), [doctor](procedures/doctor.md) |
| [`templates/`](templates/) | 문서 형식. [회의록 템플릿](templates/meeting.md)은 노션 템플릿으로 복사해 쓴다 |
| [`domains.yml`](domains.yml) | 도메인 목록 |
| [`people.yml`](people.yml) | 팀원 목록. 채팅 원본의 말한 사람(`author`)과 액션 아이템 담당자(`assignee`)를 이 이름으로 적는다. 목록에 없는 사람은 "알 수 없음" |
| [`platform-repository.yml`](platform-repository.yml) | 플랫폼별 코드 레포 목록. 설정 스크립트가 이 목록으로 clone하고, 스킬이 이 목록으로 레포를 찾는다 |
| [`scripts/`](scripts/) | 생성 파일 만들기, 형식 검사, 주간 위키 점검, 작업 공간 설정 스크립트 |
| [`plugin/`](plugin/) | Claude Code 플러그인(ingest, ask, proposal, doctor 스킬). 마켓플레이스 정의는 [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) |
| [`agents/skills/`](agents/skills/) | Codex·Pi용 스킬(`gguk-ingest`, `gguk-ask`, `gguk-proposal`, `gguk-doctor`) |
| [`docs/`](docs/README.md) | 설계 문서: 규칙을 정한 이유, 로드맵 |
| [`assets/`](assets/) | README 이미지 |
| [`.claude/rules/`](.claude/rules/) | 위키 레포에서 문서를 고칠 때 Claude Code가 읽는 규칙 |

</details>

## 기여

위키 내용은 손으로 고치지 않고 스킬로 넣는다. 규칙, 문서, 스킬, 스크립트를 고치는 방법은 [기여 안내](CONTRIBUTING.md)에 있다.

## 라이선스

라이선스 파일을 두지 않는다. 누구나 읽을 수 있지만 재사용 권리는 주지 않는다([공개 범위](docs/public-scope.md)).
