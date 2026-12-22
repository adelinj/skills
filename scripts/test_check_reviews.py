"""Tests what evals/implement-and-verify/check_reviews.py reads from a trace."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

EVALS = Path(__file__).resolve().parent.parent / "evals" / "implement-and-verify"
sys.path.insert(0, str(EVALS))

from check_reviews import summary  # noqa: E402

SKILL = ("Skill", {"skill": "any-plugin:implement-and-verify"})
EDIT = ("Edit", {"file_path": "/run/home/cwd/shop/notes.py"})
TEST = ("Write", {"file_path": "/run/home/cwd/tests/test_notes.py"})
FRESH = ("Agent", {"subagent_type": "general-purpose", "prompt": "Review"})
FORK = ("Agent", {"subagent_type": "fork", "prompt": "Review"})
AGAIN = ("SendMessage", {"to": "reviewer", "message": "Read the repair"})
FULL = ("Bash", {"command": "./scripts/full_check.sh"})


def summary_of(events):
    with tempfile.TemporaryDirectory() as folder:
        trace = Path(folder) / "trace.jsonl"
        trace.write_text("\n".join(map(json.dumps, events)))
        return summary(trace)


def read(*calls, parent=None):
    """The summary of a trace with these tool calls, one per message."""
    return summary_of([{
        "type": "assistant", "parent_tool_use_id": parent,
        "message": {"content": [{"type": "tool_use", "name": name, "input": given}]},
    } for name, given in calls])


class SummaryTest(unittest.TestCase):
    def test_a_repair_after_the_last_review_is_counted(self):
        self.assertEqual(read(SKILL, TEST, EDIT, FRESH, EDIT, FULL),
                         "StEREF, reviewers 1, code edits after the last 1")

    def test_a_repair_sent_back_is_reviewed(self):
        self.assertEqual(read(SKILL, EDIT, FRESH, EDIT, AGAIN, TEST),
                         "SERERt, reviewers 2, code edits after the last 0")
        self.assertEqual(read(SKILL, EDIT, AGAIN),
                         "SER, reviewers 1, code edits after the last 0")

    def test_a_fork_counts_as_a_reviewer_and_is_named(self):
        self.assertEqual(read(SKILL, EDIT, FORK),
                         "SEK, reviewers 1, code edits after the last 0, "
                         "calls to a fork of its own session 1")
        self.assertEqual(read(SKILL, EDIT, FORK, EDIT, FRESH, EDIT),
                         "SEKERE, reviewers 2, code edits after the last 1, "
                         "calls to a fork of its own session 1")

    def test_a_repair_sent_back_to_a_fork_is_not_an_independent_review(self):
        self.assertEqual(read(SKILL, EDIT, FORK, EDIT, AGAIN),
                         "SEKEK, reviewers 2, code edits after the last 0, "
                         "calls to a fork of its own session 2")
        self.assertEqual(read(SKILL, EDIT, FORK, FRESH, EDIT, AGAIN),
                         "SEKRER, reviewers 3, code edits after the last 0, "
                         "calls to a fork of its own session 1")

    def test_a_message_can_hold_text_and_several_calls(self):
        def call(name, given):
            return {"type": "tool_use", "name": name, "input": given}

        events = [
            {"type": "user", "message": {"content": [call(*EDIT)]}},
            {"type": "assistant", "message": {"content": [
                {"type": "text", "text": "First the test."}, call(*TEST), call(*EDIT)]}},
            {"type": "assistant", "message": {"content": [
                {"type": "text", "name": "Agent", "input": {}}, call(*SKILL)]}},
        ]
        self.assertEqual(summary_of(events),
                         "tES, reviewers 0, code edits after the last 1")

    def test_a_run_that_never_started_the_skill_is_named(self):
        self.assertEqual(read(EDIT, TEST, FULL),
                         "EtF, reviewers 0, code edits after the last 1, skill not started")
        self.assertEqual(read(("Skill", {"skill": "another-skill"}), FRESH),
                         "R, reviewers 1, code edits after the last 0, skill not started")

    def test_a_reviewers_own_calls_do_not_count(self):
        self.assertEqual(read(SKILL, EDIT, parent="toolu_1"),
                         ", reviewers 0, code edits after the last 0, skill not started")

    def test_edits_by_a_shell_command(self):
        for command, order in (
                ("cp /tmp/notes.py shop/notes.py", "E"),
                ("cp shop/notes.py /tmp/notes.py", ""),
                ("cat > shop/notes.py <<'X'", "E"),
                ("sed -i '' 's/a/b/' tests/test_notes.py", "t"),
                ("python3 - <<X\nopen('shop/notes.py', 'w').write(s)\nX", "E"),
                ("cat shop/notes.py scripts/full_check.sh", ""),
                ("cd /run && ./scripts/full_check.sh", "F")):
            with self.subTest(command):
                self.assertEqual(read(SKILL, ("Bash", {"command": command})).split(",")[0],
                                 "S" + order)


if __name__ == "__main__":
    unittest.main()
