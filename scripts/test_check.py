"""Tests for the working rules' size check in check.py."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402

RULE = "- " + "x" * 98 + "\n"  # 101 bytes


def page(*blocks, fence="```markdown", close="```"):
    parts = ["# Working rules\n\nIntro.\n\n"]
    for block in blocks:
        parts.append(f"{fence}\n{block}{close}\n\nText between blocks.\n\n")
    return "".join(parts)


class WorkingRulesSize(unittest.TestCase):
    def problems(self, text, limit=300):
        with tempfile.TemporaryDirectory(prefix="skills-check-") as folder:
            path = Path(folder) / "working-rules.md"
            path.write_text(text, encoding="utf-8")
            return check.working_rules_problems(path, limit)

    def test_blocks_at_the_limit_pass(self):
        self.assertEqual(self.problems(page(RULE, RULE), limit=202), [])

    def test_blocks_over_the_limit_fail(self):
        # 101 + 101 + 2 bytes.
        self.assertIn("204 bytes, over 202", " ".join(self.problems(page(RULE, RULE, "x\n"), limit=202)))

    def test_every_fence_style_counts(self):
        for fence, close in [
            ("```md", "```"),
            ("```Markdown", "```"),
            ("```markdown ", "```"),
            ("~~~markdown", "~~~"),
            ("````markdown", "````"),
            ("```", "```"),
            ("   ```markdown", "   ```"),
        ]:
            with self.subTest(fence=fence):
                problems = self.problems(page(RULE * 4, fence=fence, close=close))
                self.assertIn("404 bytes, over 300", " ".join(problems))

    def test_a_shorter_fence_inside_a_longer_one_does_not_end_it(self):
        text = page(RULE + "```\n" + RULE * 3, fence="````markdown", close="````")
        self.assertIn("408 bytes, over 300", " ".join(self.problems(text)))

    def test_backticks_inside_a_tilde_block_do_not_end_it(self):
        text = page(RULE + "```\n" + RULE * 3, fence="~~~markdown", close="~~~")
        self.assertIn("408 bytes, over 300", " ".join(self.problems(text)))

    def test_a_fence_with_a_language_does_not_end_a_block(self):
        text = page(RULE + "```markdown\n" + RULE * 3)
        self.assertIn("416 bytes, over 300", " ".join(self.problems(text)))

    def test_size_counts_bytes_not_characters(self):
        # 100 arrows of 3 bytes each, and a newline.
        self.assertIn("301 bytes, over 300", " ".join(self.problems(page("\u2192" * 100 + "\n"))))

    def test_a_block_left_open_fails(self):
        text = page(RULE) + "```markdown\n" + RULE
        self.assertIn("never closed", " ".join(self.problems(text, limit=4096)))

    def test_a_page_with_no_blocks_fails(self):
        self.assertIn("no fenced blocks", " ".join(self.problems("# Working rules\n\nOnly text.\n")))

    def test_a_missing_page_outside_the_repository_is_reported(self):
        with tempfile.TemporaryDirectory(prefix="skills-check-") as folder:
            problems = check.working_rules_problems(Path(folder) / "missing.md", 300)
        self.assertEqual(len(problems), 1)
        self.assertIn("missing", problems[0])

    def test_the_real_page_passes(self):
        self.assertEqual(check.working_rules_problems(), [])


if __name__ == "__main__":
    unittest.main()
