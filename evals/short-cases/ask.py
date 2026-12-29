#!/usr/bin/env python3
"""Asks fresh agents what the skills tell them to do in short situations, and
compares their answers with the expected ones.

    python3 ask.py [--agent opus|sonnet|codex] [--answers N] [CASE ...]
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent.parent / "skills" / "engineering"
CHOICES = (
    "repair_now (repair it in this change now), collect (do not repair it yet, keep it for later in this "
    "same change), note_open (do not repair it in this change, write it down as open), take_out_and_note "
    "(undo that repair and write it down as open), keep_as_is, "
    "repair_with_change (an open issue from before your change: repair it with this one), leave"
)


def skill_text(only=None):
    """Every page of the skills, the main page of each first."""
    pages = sorted(SKILLS.glob(f"{only or '*'}/*.md"), key=lambda p: (p.parent.name, p.name != "SKILL.md", p.name))
    return "\n".join(f"===== {page.parent.name}/{page.name}\n{page.read_text()}" for page in pages)


def question(case, *, empty=False):
    keys = ", ".join([*case["expect"], "why"])
    choices = ("For every key except why, answer yes or no." if case.get("compare_empty") else
               f"Where a key is a finding or an issue, its value is one of: {CHOICES}. "
               "Other keys: yes or no unless the situation says otherwise.")
    return (
        "You follow the skills below in a project that uses them. Apply them to the situation and say what they "
        f"tell you to do, not what you would like better.\n\nSITUATION\n{case['text']}\n\nAnswer with JSON only, "
        f"one flat object with these keys: {keys}. {choices} why: the sentence of the "
        "skills you relied on, or 'not covered'; it is read only when an answer is wrong.\n\n"
        + ("" if empty else skill_text(case.get("only")))
    )


def ask(agent, text):
    """The agent's answer as a dictionary, empty when there is none to read."""
    with tempfile.TemporaryDirectory() as folder:
        if agent == "codex":
            answer = Path(folder) / "answer.txt"
            command = ["codex", "exec", "--sandbox", "read-only", "--skip-git-repo-check", "--ephemeral",
                       "-C", folder, "-o", str(answer), "-"]
            ran = subprocess.run(command, input=text, text=True, capture_output=True)
            said = answer.read_text() if answer.exists() else ""
        else:
            command = ["claude", "-p", "--model", agent, "--tools", "", "--no-session-persistence"]
            ran = subprocess.run(command, input=text, text=True, capture_output=True, cwd=folder)
            said = ran.stdout
    if ran.returncode:
        return {}
    found = re.search(r"\{.*\}", said, re.DOTALL)
    try:
        said = json.loads(found.group(0)) if found else {}
    except json.JSONDecodeError:
        return {}
    return said if isinstance(said, dict) else {}


def as_expected(case, answer):
    """Whether every expected key has the expected value; a missing or null one
    is no answer, not the word "none"."""
    return all(answer.get(key) is not None and str(answer[key]).lower() == value
               for key, value in case["expect"].items())


def run_case(agent, case):
    """Return a reason for failure, or None if the case passes."""
    if case.get("compare_empty"):
        skill = SKILLS / case.get("only", "") / "SKILL.md"
        if not skill.is_file() or not skill.read_text().strip():
            return "no skill text to compare"
        empty = ask(agent, question(case, empty=True))
        if any(str(empty.get(key)).lower() not in ("yes", "no") for key in case["expect"]):
            return "no complete yes/no answer without the skill"
        if as_expected(case, empty):
            return "already answered correctly without the skill"
    answer = ask(agent, question(case))
    if not as_expected(case, answer):
        got = {key: answer.get(key) for key in case["expect"]}
        return f"expected {case['expect']}, got {got}\n    {str(answer.get('why'))[:300]}"


def positive(text):
    number = int(text)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def main():
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    options.add_argument("--agent", default="opus")
    options.add_argument("--answers", type=positive, default=1)
    options.add_argument("cases", nargs="*")
    given = options.parse_args()
    cases = json.loads((HERE / "cases.json").read_text())
    unknown = set(given.cases) - {case["id"] for case in cases}
    if unknown:
        sys.exit(f"no such case: {', '.join(sorted(unknown))}")
    asked = [case for case in cases if not given.cases or case["id"] in given.cases for _ in range(given.answers)]
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(lambda case: run_case(given.agent, case), asked))
    wrong = [(case, reason) for case, reason in zip(asked, results) if reason]
    for case, reason in wrong:
        print(f"{case['id']}: {reason}")
    print(f"{len(asked) - len(wrong)} of {len(asked)} answers as expected")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
