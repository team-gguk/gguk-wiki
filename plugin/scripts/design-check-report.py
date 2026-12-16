#!/usr/bin/env python3
"""디자인 검증 결과를 HTML로 만들어 브라우저로 연다.
procedures/design-check.md의 「점수」와 「결과 보고」를 따른다. 표준 라이브러리만 쓴다.

    design-check-report.py < result.json
    design-check-report.py --template report.html --repo-url https://github.com/<조직>/<레포> --no-open < result.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import webbrowser
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from pathlib import Path

TEMPLATE = "templates/design-check-report.html"
PLACEHOLDER = "/*GGUK_DESIGN_CHECK_DATA*/"

# procedures/design-check.md의 「요구 항목」과 「점수」
CATEGORIES = {
    "screen": ("필요한 화면과 요소가 있나", 35),
    "policy": ("수치·문구·옵션이 맞나", 30),
    "state": ("빈 화면·오류 화면이 있나", 15),
    "flow": ("화면 이동이 맞나", 20),
}
JUDGED = {"met": "위키대로 만든 것", "missing": "빠진 것", "conflict": "위키와 다르게 만든 것"}
EXCLUDED = {"unverifiable", "tbd", "out_of_scope"}


class InputError(Exception):
    pass


def wiki_dir() -> Path:
    """plugin/scripts/wiki-show.sh와 같은 순서로 위키 clone 위치를 정한다."""
    home = os.environ.get("GGUK_HOME")
    record = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "gguk" / "home"
    if not home and record.is_file():
        home = record.read_text(encoding="utf-8").splitlines()[0].strip()
    return Path(home or Path.home() / "gguk") / "gguk-wiki"


def git(wiki: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(wiki), *args], check=True, capture_output=True, text=True).stdout


def repo_url(wiki: Path) -> str:
    url = git(wiki, "remote", "get-url", "origin").strip()
    url = re.sub(r"^git@github\.com:", "https://github.com/", url)
    return re.sub(r"\.git$", "", url)


def one_decimal(value: Fraction) -> str:
    d = Decimal(value.numerator) / Decimal(value.denominator)
    return str(d.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def need(obj: dict, key: str, where: str, kind=str):
    value = obj.get(key)
    if not isinstance(value, kind) or (isinstance(value, str) and not value.strip()):
        raise InputError(f"{where}: `{key}`가 없거나 형식이 틀렸습니다")
    return value


def check_items(section: dict, where: str) -> list[dict]:
    items = need(section, "items", where, list)
    for i, item in enumerate(items):
        where_item = f"{where}.items[{i}]"
        need(item, "title", where_item)
        category = need(item, "category", where_item)
        verdict = need(item, "verdict", where_item)
        if category not in CATEGORIES:
            raise InputError(f"{where_item}: `category`는 {', '.join(CATEGORIES)} 중 하나입니다")
        if verdict not in JUDGED and verdict not in EXCLUDED:
            raise InputError(f"{where_item}: `verdict`는 {', '.join([*JUDGED, *sorted(EXCLUDED)])} 중 하나입니다")
        if verdict != "out_of_scope":
            need(item, "group", where_item)
            need(item, "evidence", where_item)
        if verdict in ("met", "conflict"):
            need(item, "node_url", where_item)
        if verdict == "conflict":
            need(item, "wiki_value", where_item)
            need(item, "figma_value", where_item)
        if verdict == "missing":
            need(item, "searched", where_item, list)
        if verdict == "unverifiable":
            need(item, "reason", where_item)
        if item.get("unsure") and verdict not in JUDGED:
            raise InputError(f"{where_item}: `unsure`는 met, missing, conflict에만 붙입니다")
    return items


def score(items: list[dict]) -> tuple[dict, list[dict]]:
    """총점, 범위, 분류 점수. 판정할 항목이 없는 분류는 빼고 남은 가중치로 나눈다."""
    cats, sums = [], {"total": Fraction(0), "low": Fraction(0), "high": Fraction(0), "weight": 0}
    unsure = 0
    for key, (label, weight) in CATEGORIES.items():
        judged = [i for i in items if i["category"] == key and i["verdict"] in JUDGED]
        met = sum(1 for i in judged if i["verdict"] == "met")
        cat = {"label": label, "weight": weight, "met": met, "judged": len(judged), "score": None}
        if judged:
            n = len(judged)
            sure_met = sum(1 for i in judged if i["verdict"] == "met" and not i.get("unsure"))
            n_unsure = sum(1 for i in judged if i.get("unsure"))
            unsure += n_unsure
            cat["score"] = one_decimal(Fraction(met, n) * 10)
            sums["total"] += Fraction(met, n) * weight
            sums["low"] += Fraction(sure_met, n) * weight
            sums["high"] += Fraction(sure_met + n_unsure, n) * weight
            sums["weight"] += weight
        cats.append(cat)
    if not sums["weight"]:
        return {"total": None, "range": None, "unsure": 0}, cats
    scale = lambda v: one_decimal(v / sums["weight"] * 10)  # noqa: E731
    result = {"total": scale(sums["total"]), "range": None, "unsure": unsure}
    if unsure:
        result["range"] = [scale(sums["low"]), scale(sums["high"])]
    return result, cats


def build_section(section: dict, where: str, evidence_url) -> dict:
    """섹션 하나의 점수와 절별 목록."""
    for key in ("title", "scope"):
        need(section, key, where)
    items = check_items(section, where)

    def view(item: dict) -> dict:
        return {
            "title": item["title"],
            "group": item.get("group"),
            "evidence_url": evidence_url(item),
            "node_url": item.get("node_url"),
            "searched": item.get("searched") or [],
            "wiki_value": item.get("wiki_value"),
            "figma_value": item.get("figma_value"),
            "unsure": item.get("unsure"),
            "verdict": JUDGED.get(item["verdict"]),
            "reason": item.get("reason"),
            "flow_start": item.get("flow_start"),
            "not_in_proposal": bool(item.get("not_in_proposal")),
        }

    total, cats = score(items)

    groups: dict[str, dict] = {}
    for item in items:
        if item["verdict"] not in JUDGED:
            continue
        g = groups.setdefault(item["group"], {"title": item["group"], "url": evidence_url(item), "judged": 0, "items": []})
        g["judged"] += 1
        if item["verdict"] == "met":
            g["items"].append(view(item))
    for g in groups.values():
        g["met"] = len(g["items"])
    ordered = sorted((g for g in groups.values() if g["met"]), key=lambda g: g["met"] != g["judged"])

    by = lambda verdict: [view(i) for i in items if i["verdict"] == verdict]  # noqa: E731
    extras = section.get("extras") or []
    for i, extra in enumerate(extras):
        need(extra, "title", f"{where}.extras[{i}]")
        need(extra, "node_url", f"{where}.extras[{i}]")

    return {
        "title": section["title"],
        "figma_url": section.get("figma_url"),
        "scope": section["scope"],
        "frame_count": section.get("frame_count"),
        "score": total,
        "categories": cats,
        "conflict": by("conflict"),
        "missing": by("missing"),
        "unsure": [view(i) for i in items if i.get("unsure")],
        "extras": extras,
        "met_total": sum(1 for i in items if i["verdict"] == "met"),
        "groups": ordered,
        "unverifiable": by("unverifiable"),
        "tbd": by("tbd"),
        "out_of_scope": by("out_of_scope"),
    }


def check_duplicates(sections: list[dict]) -> list[str]:
    """procedures/design-check.md의 「범위」. 같은 요구 항목은 한 섹션에서만 판정한다.
    근거와 요구 항목이 같으면 결과를 만들지 않고, 근거 줄만 같으면 확인할 목록으로 돌려준다."""
    seen: dict[tuple, str] = {}
    lines: dict[tuple, list[str]] = {}
    for section in sections:
        for item in section["items"]:
            if item["verdict"] == "out_of_scope":
                continue
            at = lines.setdefault((item["evidence"], item.get("line")), [])
            if section["title"] not in at:
                at.append(section["title"])
            key = (item["evidence"], item.get("line"), " ".join(item["title"].split()))
            first = seen.setdefault(key, section["title"])
            if first != section["title"]:
                raise InputError(
                    f"요구 항목 `{item['title']}`({item['evidence']})이 `{first}`와 `{section['title']}`에 함께 있습니다. "
                    "화면이 처음 나오는 섹션에만 둡니다"
                )
    return [
        f"{path}{f'#L{line}' if isinstance(line, int) else ''}: {', '.join(titles)}"
        for (path, line), titles in lines.items() if len(titles) > 1
    ]


def build_view(data: dict, base_url: str) -> dict:
    for key in ("title", "wiki_sha", "figma_file", "figma_url", "read_at"):
        need(data, key, "결과")
    sections = need(data, "sections", "결과", list)
    if not sections:
        raise InputError("결과: `sections`가 비어 있습니다. 대조한 섹션마다 하나씩 넣습니다")
    sha = data["wiki_sha"]

    def evidence_url(item: dict) -> str | None:
        if not item.get("evidence"):
            return None
        url = f"{base_url}/blob/{sha}/{item['evidence']}"
        return f"{url}#L{item['line']}" if isinstance(item.get("line"), int) else url

    views = [build_section(s, f"sections[{n}]", evidence_url) for n, s in enumerate(sections)]
    shared = check_duplicates(sections)
    # 전체 점수는 모든 섹션의 항목을 합쳐 같은 식으로 계산한다
    total, cats = score([i for s in sections for i in s["items"]])

    version = data.get("proposal_version")
    return {
        "title": data["title"],
        "basis": f"기획서 {version}" if version else "위키 결정 (기획서 아직 없음)",
        "wiki_sha": sha,
        "figma_file": data["figma_file"],
        "figma_url": data["figma_url"],
        "read_at": data["read_at"],
        "score": total,
        "categories": cats,
        "sections": views,
        "shared_lines": shared,
    }


def render(template: str, view: dict) -> str:
    if PLACEHOLDER not in template:
        raise InputError(f"`{TEMPLATE}`에 데이터 자리({PLACEHOLDER})가 없습니다. 위키 레포 관리자에게 알려 주세요")
    payload = json.dumps(view, ensure_ascii=False).replace("</", "<\\/")
    return template.replace(PLACEHOLDER, payload)


def score_line(s: dict) -> str:
    if s["total"] is None:
        return "점수 내지 않음 (판정할 수 있는 항목이 없어요)"
    if s["range"]:
        return f"{s['total']} / 10점 (애매한 {s['unsure']}건에 따라 {s['range'][0]}~{s['range'][1]}점)"
    return f"{s['total']} / 10점"


def counts(section: dict) -> str:
    excluded = len(section["unverifiable"]) + len(section["tbd"]) + len(section["out_of_scope"])
    return " · ".join([
        f"위키와 다르게 만든 것 {len(section['conflict'])}",
        f"빠진 것 {len(section['missing'])}",
        f"한 번 더 봐 주세요 {len(section['unsure'])}",
        f"시안에만 있는 것 {len(section['extras'])}",
        f"위키대로 만든 것 {section['met_total']}",
        f"점수에서 뺀 것 {excluded}",
    ])


def summary(view: dict, path: Path, opened: bool | None) -> str:
    lines = [f"디자인 검증: {view['title']}"]
    sections = view["sections"]
    if len(sections) == 1:
        lines += [f"점수: {score_line(view['score'])}", counts(sections[0])]
    else:
        lines.append(f"전체 점수: {score_line(view['score'])}")
        for s in sections:
            lines += [f"- {s['title']}: {score_line(s['score'])}", f"  {counts(s)}"]
    if view["shared_lines"]:
        lines.append("여러 섹션에서 판정한 결정 줄 (같은 요구 항목이면 점수에 두 번 들어갔어요):")
        lines += [f"- {line}" for line in view["shared_lines"]]
    if opened is None:
        tail = "브라우저로 열지 않음"
    else:
        tail = "브라우저로 열었어요" if opened else "브라우저로 열지 못했어요. 파일을 직접 열어 주세요"
    lines.append(f"결과: {path} ({tail})")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--template", type=Path, help="템플릿 파일. 없으면 위키 default 브랜치(origin/HEAD)에서 읽는다")
    parser.add_argument("--repo-url", help="근거 링크의 레포 주소. 없으면 위키 clone의 origin에서 정한다")
    parser.add_argument("--out", type=Path, help="결과 파일. 없으면 임시 폴더에 만든다")
    parser.add_argument("--no-open", action="store_true", help="브라우저로 열지 않는다")
    args = parser.parse_args()

    try:
        try:
            data = json.load(sys.stdin)
        except json.JSONDecodeError as e:
            raise InputError(f"결과 JSON을 읽지 못했습니다: {e}") from e
        if not isinstance(data, dict):
            raise InputError("결과 JSON은 객체여야 합니다")
        wiki = wiki_dir()
        try:
            template = args.template.read_text(encoding="utf-8") if args.template else git(wiki, "show", f"origin/HEAD:{TEMPLATE}")
            base_url = args.repo_url or repo_url(wiki)
        except (OSError, subprocess.CalledProcessError) as e:
            raise InputError(f"위키 clone({wiki})에서 `{TEMPLATE}`나 레포 주소를 읽지 못했습니다") from e
        view = build_view(data, base_url.rstrip("/"))
        html = render(template, view)
    except InputError as e:
        print(f"[디자인 검증 결과를 만들지 못함] {e}", file=sys.stderr)
        return 1

    out = args.out
    if out is None:
        folder = Path(tempfile.gettempdir()) / "gguk-design-check"
        folder.mkdir(parents=True, exist_ok=True)
        out = folder / f"{dt.datetime.now():%Y%m%d-%H%M%S}.html"
    out.write_text(html, encoding="utf-8")
    opened = None if args.no_open else webbrowser.open(out.resolve().as_uri())
    print(summary(view, out, opened))
    return 0


if __name__ == "__main__":
    sys.exit(main())
