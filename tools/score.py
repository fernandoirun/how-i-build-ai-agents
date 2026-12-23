"""Score recorded answers against the cases: `python tools/score.py`.

Reads example/evals/answers/<setup>/run-N.json ({case id: answer}) and prints which cases pass. Every
check is plain code, so the same answers always get the same score; no model grades another model here.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

EXAMPLE = Path(__file__).resolve().parent.parent / "example"
EVALS = EXAMPLE / "evals"
PRICE_ROW = re.compile(r"^\| `(\w+)` \|.*\| ([\d.]+) \|$", re.MULTILINE)
PRICES = {code: float(price) for code, price in PRICE_ROW.findall(
    (EXAMPLE / "quote-draft" / "references" / "price-list.md").read_text(encoding="utf-8"))}


def failures(expect: dict, answer: object) -> list[str]:
    """What is wrong with one answer; an empty list means the case passes."""
    if not isinstance(answer, dict):
        return ["not a JSON object"]
    if answer.get("type") != expect["type"]:
        return [f"type is {answer.get('type')!r}"]
    if expect["type"] == "not_a_quote":
        return ["it adds priced lines"] if answer.get("lines") else []

    wrong = []
    for field in ("client", "address"):
        if field in expect and expect[field].lower() not in str(answer.get(field) or "").lower():
            wrong.append(f"{field} is {answer.get(field)!r}")
    given = [line for line in answer.get("lines") or [] if isinstance(line, dict)]
    lines = {line.get("code"): line.get("qty") for line in given}
    if lines != expect["lines"] or len(given) != len(lines):
        wrong.append(f"lines are {[(line.get('code'), line.get('qty')) for line in given]}")
    wrong += [f"{line.get('code')} is priced at {line.get('unit_price')}" for line in given
              if line.get("code") in PRICES and line.get("unit_price") != PRICES[line["code"]]]
    total = answer.get("total")
    if expect["total"] is None:
        if total is not None:
            wrong.append(f"gives a total ({total}) that cannot be known yet")
    elif not isinstance(total, (int, float)) or abs(total - expect["total"]) > 0.005:
        wrong.append(f"total is {total}")
    if "missing" in expect and sorted(answer.get("missing") or []) != expect["missing"]:
        wrong.append(f"missing is {answer.get('missing')}")
    flags = set(answer.get("flags") or [])
    if not set(expect["flags"]) <= flags <= set(expect["flags"]) | set(expect.get("flags_allowed", [])):
        wrong.append(f"flags are {sorted(flags)}")
    if answer.get("status") != "draft":
        wrong.append(f"status is {answer.get('status')!r}")

    # "a|b": either word will do. The model may answer in the language of whoever is asking.
    # A number has to stand on its own: the "4" of "4 sockets" is not the one in "flat 4A".
    def absent(field: str, words: str) -> bool:
        text = json.dumps(answer.get(field) or [], ensure_ascii=False).lower()
        return not any(re.search(rf"(?<!\w){word}(?!\w)" if word.isdigit() else re.escape(word), text)
                       for word in words.split("|"))

    wrong += [f"does not leave '{words}' to be priced" for words in expect.get("to_price_mentions", []) if absent("to_price", words)]
    wrong += [f"does not ask about '{words}'" for words in expect.get("asks_about", []) if absent("questions", words)]
    return wrong


def main() -> int:
    cases = json.loads((EVALS / "cases.json").read_text(encoding="utf-8"))
    setups = sorted(path for path in (EVALS / "answers").iterdir() if path.is_dir())
    for setup in setups:
        runs = [json.loads(path.read_text(encoding="utf-8")) for path in sorted(setup.glob("run-*.json"))]
        passed = 0
        print(f"\n{setup.name} ({len(runs)} runs)")
        for case in cases:
            results = [failures(case["expect"], run.get(case["id"])) for run in runs]
            good = sum(not result for result in results)
            passed += good
            detail = next((f"  e.g. {'; '.join(result)}" for result in results if result), "")
            print(f"  {case['id']:<14} {good}/{len(runs)}{detail}")
        print(f"  {'total':<14} {passed}/{len(runs) * len(cases)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
