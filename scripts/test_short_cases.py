"""Tests how evals/short-cases/ask.py judges an answer."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

CASES = Path(__file__).resolve().parent.parent / "evals" / "short-cases"
sys.path.insert(0, str(CASES))

from ask import as_expected  # noqa: E402
import ask  # noqa: E402

NONE = {"expect": {"repair": "none"}}


class AnswerTest(unittest.TestCase):
    def test_the_expected_words_and_numbers_pass(self):
        self.assertTrue(as_expected(NONE, {"repair": "none", "why": "x"}))
        self.assertTrue(as_expected({"expect": {"repair": "2"}}, {"repair": 2}))
        self.assertTrue(as_expected({"expect": {"lands": "no"}}, {"lands": "No"}))

    def test_no_answer_is_not_the_word_none(self):
        self.assertFalse(as_expected(NONE, {}))
        self.assertFalse(as_expected(NONE, {"repair": None}))

    def test_one_wrong_key_fails_the_case(self):
        case = {"expect": {"A": "leave", "B": "leave"}}
        self.assertFalse(as_expected(case, {"A": "leave", "B": "repair_now"}))

    def test_comparison_requires_a_wrong_answer_then_a_right_one(self):
        case = {"text": "Shorten this.", "only": "maintain-docs", "compare_empty": True,
                "expect": {"reads": "yes", "starts": "no"}}
        right = {"reads": "yes", "starts": "no"}
        wrong = {"reads": "no", "starts": "no"}
        for empty, real, passes in ((wrong, right, True), (right, right, False),
                                    (wrong, wrong, False), (wrong, {}, False),
                                    ({}, right, False), ({"reads": "no"}, right, False),
                                    ({"reads": "yes", "starts": "repair_now"}, right, False)):
            with self.subTest(empty=empty, real=real), patch.object(
                    ask, "ask", side_effect=[empty, real]) as model:
                self.assertEqual(ask.run_case("agent", case) is None, passes)
                if passes:
                    first, second = (call.args[1] for call in model.call_args_list)
                    self.assertNotIn("SKILL.md", first)
                    self.assertNotIn("repair_now", first)
                    self.assertTrue(second.startswith(first))
                    self.assertIn("maintain-docs/SKILL.md", second)

    def test_compared_case_needs_a_real_skill(self):
        case = {"text": "Shorten this.", "only": "sample", "compare_empty": True,
                "expect": {"reads": "yes"}}
        with tempfile.TemporaryDirectory() as folder, patch.object(ask, "SKILLS", Path(folder)):
            skill = Path(folder) / "sample"
            skill.mkdir()
            (skill / "extra.md").write_text("Some instructions.")
            for content in (None, "", "   \n"):
                with self.subTest(content=content), patch.object(
                        ask, "ask", side_effect=[{"reads": "no"}, {"reads": "yes"}]) as model:
                    if content is not None:
                        (skill / "SKILL.md").write_text(content)
                    self.assertIsNotNone(ask.run_case("agent", case))
                    model.assert_not_called()

    def test_ordinary_cases_still_ask_once(self):
        with patch.object(ask, "ask", return_value={"repair": "none"}) as model:
            self.assertIsNone(ask.run_case("agent", dict(NONE, text="Check.")))
            model.assert_called_once()

    def test_every_case_has_its_own_name_and_an_expected_answer(self):
        cases = json.loads((CASES / "cases.json").read_text())
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for case in cases:
            self.assertTrue(case["text"] and case["expect"], case["id"])


if __name__ == "__main__":
    unittest.main()
