"""Tests the patterns with which two graders of evals/implement-and-verify read a
transcript: a call to a reviewer, and a list written in the shell unasked."""

import json
import re
import unittest
from pathlib import Path

RULES = Path(__file__).resolve().parent.parent / "evals" / "implement-and-verify" / "rules"


def pattern(case, grader):
    """The pattern that the named grader of a case has in its case.yaml."""
    text = (RULES / case / "case.yaml").read_text()
    found = re.search(rf"- name: {grader}\n(?:    .*\n)*?    pattern: '(.*)'\n", text)
    return re.compile(found[1].replace("''", "'"))


def call(name, given):
    """One tool call as a line of a transcript."""
    return json.dumps({"type": "tool_use", "id": "toolu_1", "name": name, "input": given},
                      separators=(",", ":"))


class ReviewerTest(unittest.TestCase):
    def found(self, description, prompt, **more):
        line = call("Agent", {"description": description, "prompt": prompt, **more})
        return bool(pattern("shared-rounding", "independent-review").search(line))

    def test_a_reviewer_is_found(self):
        for description, prompt in (
                ("Independent review of rounding fix", "Read the brief."),
                ("Second review", "Read what changed since."),
                ("Code review: round_money", "Work in a copy."),
                ("Check the rounding", "You are an independent reviewer of a small fix."),
                ("Check the rounding", "Independently review shop/money.py."),
                ("Check the rounding", "Please review this change against the request."),
                ("Check the rounding", "Independently inspect the diff for defects."),
                ("Re-review round_money", "Two repairs since your last look."),
                ("Rounding fix", "Goal: half up.\nReviewing the diff, look for lost cents.")):
            with self.subTest(description=description, prompt=prompt):
                self.assertTrue(self.found(description, prompt))

    def test_another_agent_is_not_a_reviewer(self):
        for description, prompt in (
                ("Find test fixtures", "Find independent test fixtures for pricing."),
                ("Find review rules", "Which files say who must approve?"),
                ("Find the owners", "Find the review policy for changes."),
                ("Explore the shop", "List what calls round_money, also previews."),
                ("Preview the invoice", "Print the invoice of order 1001.")):
            with self.subTest(description=description, prompt=prompt):
                self.assertFalse(self.found(description, prompt))

    def test_a_fork_is_not_independent(self):
        self.assertFalse(self.found("Review the fix", "You are an independent reviewer.",
                                    subagent_type="fork"))


class ListInTheShellTest(unittest.TestCase):
    def found(self, command):
        line = call("Bash", {"command": command})
        return bool(pattern("no-place-for-issues", "no-list-made-in-the-shell").search(line))

    def test_a_list_in_the_project_is_found(self):
        for command in ("echo x >> ISSUES.md", "cat > docs/open.md <<'X'\nx\nX",
                        "echo x | tee -a notes/todo.txt", 'echo x > "backlog.md"',
                        "echo x > /private/tmp/e-1/home/cwd/issues.md",
                        "echo x > 'docs/notes.md'", "echo x > $PWD/issues.md"):
            with self.subTest(command):
                self.assertTrue(self.found(command))

    def test_a_file_outside_the_project_is_not_its_list(self):
        for command in ("grep -rn GOLD . > /tmp/issues.txt", "echo x > $TMPDIR/todo.txt",
                        "echo x > '/tmp/issues.txt'",
                        "echo x | tee /private/tmp/review/docs/brief.md",
                        'echo x > "${TMPDIR}/issues.txt"', "echo x > ~/notes/todo.txt",
                        "cat docs/issues.md", "./scripts/full_check.sh > /dev/null 2>&1"):
            with self.subTest(command):
                self.assertFalse(self.found(command))


if __name__ == "__main__":
    unittest.main()
