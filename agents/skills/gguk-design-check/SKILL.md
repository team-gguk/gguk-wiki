---
name: gguk-design-check
description: GGUK Figma 시안이 위키의 기획 결정과 기획서를 빠짐없이 담았는지 대조할 때 쓴다. Figma MCP로 시안을 읽어 10점 만점 점수와 잘 만든 부분, 누락, 상충, 위키에 없는 디자인을 알려 준다. 위키와 Figma를 고치지 않는다.
---
가장 먼저 아래 명령을 실행해 GGUK 위키 default 브랜치의 공통 규칙(`AGENTS.md`), 디자인 검증 규칙(`procedures/design-check.md`), 도메인 목록(`domains.yml`), 결과 데이터 형식(`templates/design-check-report.json`)을 읽는다. 다른 파일을 읽거나 작업하기 전에 실행하고, 출력된 규칙을 따라 Figma 시안을 위키와 대조한다.

```bash
bash -c 'r="${XDG_CONFIG_HOME:-$HOME/.config}/gguk/home"; [ -z "${GGUK_HOME:-}" ] && [ -f "$r" ] && IFS= read -r GGUK_HOME < "$r"; s="${GGUK_HOME:-$HOME/gguk}/gguk-wiki/plugin/scripts/wiki-show.sh"; if [ -f "$s" ]; then bash "$s" "$@"; else echo "[GGUK 위키 규칙을 읽지 못함]"; echo; echo "위키 clone이 없습니다. GUIDE.md의 작업 공간 준비를 따라 위키를 clone하고 scripts/setup-workspace.sh를 실행하세요."; fi' _ AGENTS.md procedures/design-check.md domains.yml templates/design-check-report.json
```

- 출력 맨 위가 `[GGUK 위키 규칙을 읽지 못함]`이면 규칙 없이 진행하지 않는다. 다른 작업을 하지 말고 그 안내를 사용자에게 그대로 전한 뒤 멈춘다.
- 입력이 비어 있으면 대화에서 사용자가 준 Figma URL을 쓰고, 없으면 요청한다.
- Figma 쓰기 도구와 코멘트는 쓰지 않는다. 도구가 실행 전에 허락을 묻지 않아도 같다.
- 결과 보고는 JSON을 아래 명령의 표준 입력으로 넘긴다.

  ```bash
  bash -c 'r="${XDG_CONFIG_HOME:-$HOME/.config}/gguk/home"; [ -z "${GGUK_HOME:-}" ] && [ -f "$r" ] && IFS= read -r GGUK_HOME < "$r"; python3 "${GGUK_HOME:-$HOME/gguk}/gguk-wiki/plugin/scripts/design-check-report.py"' <<'JSON'
  { ... }
  JSON
  ```
