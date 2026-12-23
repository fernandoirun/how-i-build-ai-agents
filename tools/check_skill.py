"""Check a skill folder before trusting it: `python tools/check_skill.py example/quote-draft`.

A skill is text that steers a model, so it deserves the same gate as code: a valid header, links that
exist, a size the model can hold, and no secrets or personal data left inside.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)")
MAX_NAME, MAX_DESCRIPTION, MAX_LINES = 64, 1024, 500
FORBIDDEN = {
    "an API key": re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"),
    "a private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "an e-mail address": re.compile(r"\b[\w.+-]+@(?!example\.)[\w-]+\.[a-z]{2,}\b", re.I),
    "a phone number": re.compile(r"(?<!\d)(?:\+34[ -]?)?[6789]\d{2}[ -]?\d{3}[ -]?\d{3}(?!\d)"),
    "an IP address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
}


def header(text: str) -> dict[str, str]:
    """The `key: value` lines between the two `---`. Enough for a skill header; not a YAML parser."""
    parts = text.split("---\n", 2)
    if len(parts) < 3 or parts[0].strip():
        return {}
    pairs = (line.split(":", 1) for line in parts[1].splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}


def problems(folder: Path) -> list[str]:
    skill = folder / "SKILL.md"
    if not skill.is_file():
        return ["there is no SKILL.md"]
    text = skill.read_text(encoding="utf-8")
    head, found = header(text), []

    name = head.get("name", "")
    if not NAME.fullmatch(name) or len(name) > MAX_NAME:
        found.append(f"name must be lowercase words joined by hyphens, up to {MAX_NAME} characters")
    elif name != folder.resolve().name:
        found.append(f"name is '{name}' but the folder is '{folder.resolve().name}'")

    description = head.get("description", "")
    if not description or len(description) > MAX_DESCRIPTION:
        found.append(f"description is needed, up to {MAX_DESCRIPTION} characters")
    elif "use when" not in description.lower():
        found.append("description does not say when to use it ('Use when ...')")

    if len(text.splitlines()) > MAX_LINES:
        found.append(f"SKILL.md is over {MAX_LINES} lines: move detail to references/")

    root = folder.resolve()
    for target in LINK.findall(text):
        path = (folder / target.split("#")[0]).resolve()
        if not path.is_relative_to(root):
            found.append(f"link leaves the skill folder: {target}")
        elif not path.exists():
            found.append(f"broken link: {target}")

    for path in sorted(folder.rglob("*")):
        if path.is_file():
            content = path.read_text(encoding="utf-8", errors="replace")
            found += [f"{path.relative_to(folder).as_posix()} contains {what}"
                      for what, pattern in FORBIDDEN.items() if pattern.search(content)]
    return found


def main(arguments: list[str]) -> int:
    if not arguments:
        print("usage: python tools/check_skill.py FOLDER [FOLDER ...]")
        return 2
    failed = False
    for folder in map(Path, arguments):
        found = problems(folder)
        failed |= bool(found)
        print(f"{'FAIL' if found else 'ok  '} {folder.as_posix()}")
        for problem in found:
            print(f"     - {problem}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
