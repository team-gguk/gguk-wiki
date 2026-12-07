# 자주 묻는 것

팀원이 GGUK 위키를 쓰며 자주 묻는 것이다. 설치와 사용법은 [사용 안내](GUIDE.md)에 있다.

## 위키를 pull해야 하나?

아니다. ask와 doctor는 부를 때마다 위키를 fetch하고 default 브랜치(`origin/HEAD`)를 읽는다([읽는 기준](docs/retrieval.md#읽는-기준)). ingest, proposal, doctor의 판정 기록은 시작할 때 default 브랜치를 최신으로 맞춘다.

다음 경우에만 pull한다.

- 에디터로 위키 파일을 직접 볼 때
- 설정 스크립트를 다시 실행할 때. 위키 clone의 `platform-repository.yml`로 clone할 레포를 정한다.
- Codex·Pi용 스킬(`agents/skills/`)이 바뀌었을 때. 링크가 위키 clone을 가리킨다. Windows에서는 링크 대신 복사본이 설치되므로 pull한 뒤 설정 스크립트도 다시 실행한다.

오프라인이거나 Codex 샌드박스가 네트워크를 막아 fetch하지 못하면 마지막으로 받은 상태를 읽고, 답에 기준 시각이 붙는다.

## 규칙이 바뀌면 다시 설치해야 하나?

아니다. 스킬은 부를 때마다 위키 default 브랜치에서 규칙을 읽는다([규칙 주입](docs/plugin.md#규칙-주입)).

## Claude Code 플러그인은 어떻게 업데이트하나?

마켓플레이스를 등록한 레포에서 연 세션은 플러그인을 자동으로 업데이트한다([설치와 배포](docs/plugin.md#설치와-배포)). `Plugin updated` 알림이 뜨면 `/reload-plugins`를 실행하거나 새 세션을 연다. 직접 업데이트하려면 다음을 실행한다.

```bash
claude plugin marketplace update gguk
claude plugin update gguk-wiki@gguk
```

## 노션 회의록을 MCP로 넣으려면?

노션 MCP(`https://mcp.notion.com/mcp`)를 `notion`이라는 이름으로 추가한다. 노션 워크스페이스 멤버만 연결할 수 있다.

| 도구 | 추가 방법 |
| --- | --- |
| Claude Code | `claude mcp add --transport http notion https://mcp.notion.com/mcp` 실행 후 `/mcp`에서 인증 |
| Codex | `codex mcp add notion --url https://mcp.notion.com/mcp` |
| Pi | `~/.pi/agent/mcp.json`에 적는다 |

## Codex·Pi에서 다른 점은?

- Codex는 ingest, proposal, doctor의 브랜치 생성, 커밋, 이슈와 PR 생성을 승인받아 실행한다.
- Pi는 명령마다 허락을 묻지 않는다. 대신 스킬이 PR이나 이슈를 만들기 전에 변경 요약이나 발견 목록을 보여 주고 확인을 받는다.

이유와 확인한 범위는 [다른 LLM 도구](docs/other-tools.md#도구별-차이)에 있다.
