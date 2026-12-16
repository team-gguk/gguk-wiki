# GGUK 위키 사용 안내

팀원이 각자 PC의 Claude Code, Codex, Pi로 GGUK 위키를 쓰는 방법이다. 처음 쓸 때 [작업 공간을 준비](#작업-공간-준비)하고 [쓰는 도구에 스킬을 설치](#도구별-설치)한다. 필요한 도구와 권한은 [필요 조건](docs/workspace.md#필요-조건)에 있다.

## 작업 공간 준비

모두 처음에 한 번 실행한다. Windows에서는 Git Bash에서 실행한다.

```bash
git clone https://github.com/team-gguk/gguk-wiki.git ~/gguk/gguk-wiki
~/gguk/gguk-wiki/scripts/setup-workspace.sh
```

위키와 코드 레포 3개가 한 폴더 아래에 모인다. 스킬은 레포 위치를 묻지 않고 이 폴더를 읽는다.

```text
~/gguk/                  # 작업 공간. 다른 폴더에 둘 수 있다
├── gguk-wiki/
├── gguk-node/
├── gguk-android/
└── gguk-iOS/
```

- 다른 폴더에 두려면 두 명령의 `~/gguk`만 그 폴더로 바꿔 실행한다. 설정 스크립트가 위치를 기록하므로 따로 설정할 것은 없다.
- 작업용 clone이 따로 있어도 이 폴더에 별도로 clone한다.
- 끝나면 레포별 상태, 작업 공간 위치 기록, Codex·Pi용 스킬 설치 결과를 요약해 보여 준다. "실패"가 있으면 이유를 확인하고 다시 실행한다. 이미 있는 것은 건너뛰므로 여러 번 실행해도 된다.
- 위키에 정보를 넣거나(ingest) 기획서를 갱신하려면(proposal) `gh`를 설치하고 `gh auth login`으로 로그인한다. 조회만 하면 필요 없다.

스크립트가 하는 일과 그 이유는 [설정 스크립트](docs/workspace.md#설정-스크립트)에 있다.

## 도구별 설치

### Claude Code

처음에 한 번 실행한다. Claude Code v2.1.292 이상이 필요하다.

```bash
export CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1
claude plugin install gguk-wiki --marketplace team-gguk/gguk-wiki --scope user
```

- `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`은 GitHub SSH 키가 없는 사람에게 필요하다. 없으면 플러그인 업데이트가 실패하므로 셸 설정 파일(`~/.zshrc`, `~/.bashrc`)에도 넣는다. Windows에서 PowerShell로 Claude Code를 실행하면 `setx CLAUDE_CODE_PLUGIN_PREFER_HTTPS 1`로 설정한다.
- `--scope user`로 설치하면 코드 레포 3곳과 위키 레포 어디서든 쓸 수 있다.
- 열려 있는 세션에는 `/reload-plugins`를 실행해야 적용된다.

### Codex와 Pi

[작업 공간 준비](#작업-공간-준비)의 설정 스크립트가 스킬 `gguk-ask`, `gguk-ingest`, `gguk-proposal`, `gguk-doctor`, `gguk-design-check`를 `~/.agents/skills/`에 링크한다. Codex와 Pi 모두 이 폴더를 읽으므로 따로 할 일은 없다. 열려 있는 세션에서 스킬이 보이지 않으면 새 세션을 연다.

## 디자인 검증 준비

Figma 시안을 위키와 대조하는 사람(디자이너)만 한다. [작업 공간 준비](#작업-공간-준비)와 [Claude Code 설치](#claude-code)를 마친 뒤 한 번 실행한다. `gh`는 필요 없다.

```bash
claude plugin install figma@claude-plugins-official --scope user
```

- Claude Code 세션에서 `/mcp`를 열고 `plugin:figma:figma`를 골라 Figma 계정으로 인증한다. 대조할 Figma 파일을 볼 수 있는 계정이어야 한다.
- Professional 이상 플랜의 Full 또는 Dev 시트가 필요하다. Professional은 하루 200회, 분당 10회까지 부를 수 있다. View·Collab 시트와 Starter 플랜은 한 달 20회라 대조가 중간에 멈춘다([Figma MCP 호출 한도](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/)).
- 인증하지 않고 부르면 스킬이 이 절을 안내하고 멈춘다.

## 사용법

| 할 일 | Claude Code | Codex | Pi |
| --- | --- | --- | --- |
| 조회 (ask) | `/gguk-wiki:ask <질문>` | `$gguk-ask <질문>` | `/skill:gguk-ask <질문>` |
| 넣기 (ingest) | `/gguk-wiki:ingest <입력>` | `$gguk-ingest <입력>` | `/skill:gguk-ingest <입력>` |
| 기획서 갱신 (proposal) | `/gguk-wiki:proposal [범위]` | `$gguk-proposal [범위]` | `/skill:gguk-proposal [범위]` |
| 위키 점검 (doctor) | `/gguk-wiki:doctor [범위 \| #이슈]` | `$gguk-doctor [범위 \| #이슈]` | `/skill:gguk-doctor [범위 \| #이슈]` |
| 디자인 검증 (design-check) | `/gguk-wiki:design-check <Figma URL>` | `$gguk-design-check <Figma URL>` | `/skill:gguk-design-check <Figma URL>` |

예:

```text
/gguk-wiki:ask 보관함에서 방을 지우면 어떻게 돼?
/gguk-wiki:ingest ~/Downloads/2026-11-10-결제-정책.md
/gguk-wiki:proposal        # 위키에서 바뀐 결정을 찾아 기획서 갱신 PR을 만든다
/gguk-wiki:doctor          # 지난 점검 뒤로 들어온 결정을 점검해 이슈를 연다
/gguk-wiki:doctor #41      # 이슈의 판정을 기록하는 PR을 만든다
/gguk-wiki:design-check https://www.figma.com/design/...?node-id=6368-107039   # 시안을 위키와 대조해 점수를 낸다
```

- 명령 없이 GGUK의 정책이나 다른 플랫폼 구현을 물어도 도구가 필요하면 스킬을 부른다. 부르지 않으면 위 명령으로 직접 부른다.
- ingest는 PR을 만든다. PR이 merge되어야 위키에 반영되고, 그 전에는 조회에 나오지 않는다. ingest가 받는 입력(회의록 파일, 노션 URL, STT 요약, 채팅 등)은 [ingest 규칙](procedures/ingest.md#입력)에 있다.
- 기획서는 [`proposal/project-proposal.md`](proposal/)다. 직접 고치지 않는다. 바꿀 내용은 ingest로 위키에 넣고 merge한 뒤 proposal로 갱신한다([기획서 규칙](procedures/proposal.md)). 버전마다 바뀐 내용은 [`proposal/revisions.md`](proposal/)에 남고, 지난 버전 전체는 `proposal-v1.2.0` 같은 [버전 태그](docs/ci.md#기획서-버전-태그)로 연다.
- design-check는 Figma URL에서 대조할 도메인을 추정해 보여 주고, 확인받은 뒤 점수(10점 만점)와 잘 만든 부분, 누락, 상충, 위키에 없는 디자인을 HTML 결과 화면으로 브라우저에 띄운다. 터미널에는 점수와 건수, 결과 파일 경로만 나온다. 위키와 Figma는 고치지 않는다. 상충이나 위키에 없는 디자인은 디자인 리뷰에서 정해 ingest로 넣는다([디자인 검증 규칙](procedures/design-check.md)).
- 위키 점검 이슈(`wiki-check` 라벨)는 매주 월요일 자동으로도 열린다. 고칠 내용은 ingest로 넣고, 문제가 아니거나 지금도 맞는 항목은 doctor로 판정을 기록한다([위키 점검 규칙](procedures/doctor.md)).

설치나 사용 중 궁금한 점은 [자주 묻는 것](FAQ.md)에 있다.
