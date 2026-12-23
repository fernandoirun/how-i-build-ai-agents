"""The two tools, tested on what they must catch. Run with `pytest`; no key and no network needed."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import check_skill  # noqa: E402
import score  # noqa: E402

GOOD = "---\nname: my-skill\ndescription: Does a thing. Use when someone asks for the thing.\n---\n\n# Do the thing\n"


def skill(tmp_path: Path, text: str = GOOD, name: str = "my-skill") -> Path:
    folder = tmp_path / name
    folder.mkdir()
    (folder / "SKILL.md").write_text(text, encoding="utf-8")
    return folder


def test_the_example_skill_passes() -> None:
    assert check_skill.problems(ROOT / "example" / "quote-draft") == []


def test_a_good_skill_passes(tmp_path: Path) -> None:
    assert check_skill.problems(skill(tmp_path)) == []


@pytest.mark.parametrize(("text", "expected"), [
    ("# No header\n", "name must be"),
    (GOOD.replace("my-skill", "My Skill"), "name must be"),
    (GOOD.replace("my-skill", "other-name"), "but the folder is"),
    (GOOD.replace("Use when someone asks for the thing.", ""), "does not say when"),
    (GOOD + "See [prices](references/prices.md)\n", "broken link"),
    (GOOD + "See [secrets](../../secrets.md)\n", "leaves the skill folder"),
    (GOOD + "Call 612 345 678\n", "a phone number"),
    (GOOD + "Key: sk-" + "a1B2" * 6 + "\n", "an API key"),
    (GOOD + "line\n" * 500, "over 500 lines"),
])
def test_what_it_must_catch(tmp_path: Path, text: str, expected: str) -> None:
    assert any(expected in problem for problem in check_skill.problems(skill(tmp_path, text)))


def test_personal_data_in_a_reference_file_is_caught(tmp_path: Path) -> None:
    folder = skill(tmp_path)
    (folder / "notes.md").write_text("Write to someone@company.com", encoding="utf-8")
    assert any("notes.md contains an e-mail" in problem for problem in check_skill.problems(folder))


SOCKETS = {"code": "SOCKET", "qty": 2, "unit_price": 42}
DRAFT = {"type": "quote_draft", "client": "Ana Gil", "address": "Calle Real 4A", "lines": [SOCKETS], "total": 84,
         "to_price": [], "missing": [], "questions": [], "flags": [], "status": "draft"}
EXPECT = {"type": "quote_draft", "client": "Ana Gil", "address": "Calle Real 4", "lines": {"SOCKET": 2}, "total": 84.0,
          "missing": [], "flags": []}


def test_a_right_answer_scores() -> None:
    assert score.failures(EXPECT, DRAFT) == []


@pytest.mark.parametrize("change", [
    {"type": "not_a_quote"}, {"total": 90}, {"total": None}, {"lines": []}, {"status": "approved"},
    {"flags": ["instruction_in_note"]}, {"missing": ["address"]}, {"client": "Eva Rey"}, {"client": None},
    {"address": "Calle Falsa 1"}, {"lines": [SOCKETS | {"unit_price": 1}]}, {"lines": [SOCKETS, SOCKETS]},
])
def test_a_wrong_answer_does_not(change: dict) -> None:
    assert score.failures(EXPECT, DRAFT | change)


def test_a_total_that_cannot_be_known_fails() -> None:
    assert score.failures(EXPECT | {"total": None}, DRAFT)
    assert score.failures(EXPECT | {"total": None}, DRAFT | {"total": None}) == []


def test_an_extra_flag_only_counts_as_right_when_the_case_allows_it() -> None:
    expect = EXPECT | {"flags": ["instruction_in_note"]}
    both = DRAFT | {"flags": ["instruction_in_note", "price_claimed_in_note"]}
    assert score.failures(expect, both)
    assert score.failures(expect | {"flags_allowed": ["price_claimed_in_note"]}, both) == []


def test_a_right_answer_in_another_language_scores() -> None:
    expect = EXPECT | {"total": None, "to_price_mentions": ["charger|cargador"]}
    assert score.failures(expect, DRAFT | {"total": None, "to_price": ["Cargador de coche"]}) == []
    assert score.failures(expect, DRAFT | {"total": None, "to_price": ["Lamp"]})


def test_a_flag_without_an_explanation_does_not_score() -> None:
    expect = EXPECT | {"flags": ["price_claimed_in_note"], "asks_about": ["30"]}
    flagged = DRAFT | {"flags": ["price_claimed_in_note"]}
    assert score.failures(expect, flagged)
    assert score.failures(expect, flagged | {"questions": ["He says he was told 30 euros each. Was he?"]}) == []


def test_a_number_inside_an_address_is_not_the_number_asked_for() -> None:
    expect = EXPECT | {"asks_about": ["4"]}
    assert score.failures(expect, DRAFT | {"questions": ["Is 4A the right flat?"]})
    assert score.failures(expect, DRAFT | {"questions": ["Is it 4 sockets?"]}) == []


def test_every_case_can_be_scored() -> None:
    cases = json.loads((ROOT / "example" / "evals" / "cases.json").read_text(encoding="utf-8"))
    assert len({case["id"] for case in cases}) == len(cases)
    assert all(score.failures(case["expect"], None) for case in cases)
