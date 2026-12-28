"""Tests how evals/short-cases/ask.py judges an answer."""

import json
import sys
import unittest
from pathlib import Path

CASES = Path(__file__).resolve().parent.parent / "evals" / "short-cases"
sys.path.insert(0, str(CASES))

from ask import as_expected  # noqa: E402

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

    def test_every_case_has_its_own_name_and_an_expected_answer(self):
        cases = json.loads((CASES / "cases.json").read_text())
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for case in cases:
            self.assertTrue(case["text"] and case["expect"], case["id"])


if __name__ == "__main__":
    unittest.main()
