---
name: design-check
description: GGUK Figma 시안이 위키의 기획 결정과 기획서를 빠짐없이 담았는지 대조할 때 쓴다. Figma MCP로 시안을 읽어 10점 만점 점수와 잘 만든 부분, 누락, 상충, 위키에 없는 디자인을 알려 준다. 위키와 Figma를 고치지 않는다.
argument-hint: <Figma URL>
model: opus
allowed-tools:
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/wiki-show.sh *)
  - Bash(git -C * fetch *)
  - Bash(git -C * remote set-head *)
  - Bash(git -C * grep *)
  - Bash(git -C * show *)
  - Bash(git -C * log *)
  - Bash(git -C * rev-parse *)
  - Bash(git -C * ls-tree *)
  - Bash(jq -r *)
  - Bash(grep -E *)
  - Bash(sed -E *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/design-check-report.py *)
  - mcp__plugin_figma_figma__create_session
  - mcp__plugin_figma_figma__get_metadata
  - mcp__plugin_figma_figma__get_screenshot
---
아래는 GGUK 위키 default 브랜치의 공통 규칙(`AGENTS.md`), 디자인 검증 규칙(`procedures/design-check.md`), 도메인 목록(`domains.yml`), 결과 데이터 형식(`templates/design-check-report.json`)이다. 이 규칙을 따라 Figma 시안을 위키와 대조한다.

- 맨 위가 `[GGUK 위키 규칙을 읽지 못함]`이면 규칙 없이 진행하지 않는다. 다른 작업을 하지 말고 그 안내를 사용자에게 그대로 전한 뒤 멈춘다.
- 입력이 비어 있으면 대화에서 사용자가 준 Figma URL을 쓰고, 없으면 요청한다.
- 결과 보고는 JSON을 아래 명령의 표준 입력으로 넘긴다.

  ```bash
  ${CLAUDE_PLUGIN_ROOT}/scripts/design-check-report.py <<'JSON'
  { ... }
  JSON
  ```

!`"${CLAUDE_PLUGIN_ROOT}/scripts/wiki-show.sh" AGENTS.md procedures/design-check.md domains.yml templates/design-check-report.json`

입력: $ARGUMENTS
