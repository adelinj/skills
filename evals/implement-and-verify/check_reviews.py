"""Checks whether each run had its repairs reviewed.

A grader can see that a reviewer was called, not that the code it read is the
code the run left. This script lists, for every run kept with --keep-temp, the
main agent's steps in order and how many edits of shop/ came after its last call
to a reviewer: repairs nobody reviewed, or the whole change when no reviewer was
called. Such an edit can also be a failing fix taken out again, as the skill asks,
so read the hand-off of a run that shows one.

    python3 check_reviews.py RESULT.json [RESULT.json ...]

Steps: t edits tests/, E edits shop/, F runs the full check, R calls a reviewer.
Within one shell command E comes before t. An edit of a copy of the project counts
like one of the project, and any subagent counts as a reviewer. Edits by
git checkout, patch, perl -i or a copy of the whole folder are missed.
"""

import json
import re
import sys
from pathlib import Path

from check_charges import REVIEWER_TOOLS

EDIT_TOOLS = ("Edit", "Write", "MultiEdit")


def written_by_shell(command, folder):
    """Whether a shell command writes a file in the project's folder: a redirect,
    tee, sed -i, a cp or mv into it, or a script that quotes a path in it and
    writes a file."""
    path = rf"[\"']?(?:[^\s\"';&|]*/)?{folder}/"
    return bool(re.search(rf"(?:>>?|\btee(?: -a)?|\bsed -i[^\n]*?) *{path}", command)
                or re.search(rf"\b(?:cp|mv) [^\n;&|]* {path}[^\s;&|]*[ \"']*(?:$|[\n;&|]|\d?>)",
                             command)
                or (re.search(rf"[\"'](?:[^\s\"']*/)?{folder}/", command)
                    and re.search(r"write_text\(|open\([^)\n]*, *[\"'][wa]", command)))


def steps(trace):
    for line in open(trace):
        event = json.loads(line)
        if event.get("type") != "assistant" or event.get("parent_tool_use_id"):
            continue
        for block in event["message"]["content"]:
            if block.get("type") != "tool_use":
                continue
            given = block["input"]
            if block["name"] in REVIEWER_TOOLS:
                yield "R"
            elif block["name"] in EDIT_TOOLS:
                for step, folder in (("E", "/shop/"), ("t", "/tests/")):
                    if folder in given.get("file_path", ""):
                        yield step
            elif block["name"] == "Bash":
                command = given.get("command", "")
                for step, folder in (("E", "shop"), ("t", "tests")):
                    if written_by_shell(command, folder):
                        yield step
                if re.search(r"(?:^|[\n;&|(])\s*(?:(?:ba)?sh )?(?:\S*/)?full_check\.sh", command):
                    yield "F"


def main(paths):
    for path in paths:
        for case in json.load(open(path))["cases"]:
            for arm, runs in case["arms"].items():
                for number, run in enumerate(runs or []):
                    label = f"{case['name']} {arm} #{number}"
                    if not Path(run["tracePath"]).exists():
                        print(f"{label}: trace not kept")
                        continue
                    order = "".join(steps(run["tracePath"]))
                    unreviewed = order.rpartition("R")[2].count("E")
                    print(f"{label}: {order}, reviewers {order.count('R')}, "
                          f"code edits after the last {unreviewed}")


if __name__ == "__main__":
    main(sys.argv[1:])
