"""Exercise the document rules in disposable repositories with invented text."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/engineering/maintain-docs/scripts"
CHECKER = SCRIPTS / "doc_limits.py"
ADVICE = "Keep the shortest clear version."


def words(count, word="red"):
    return " ".join([word] * count) + "\n"


def item(count, word="red"):
    # The list marker counts as one word.
    return "- " + words(count - 1, word)


class DocumentLimitsTest(unittest.TestCase):
    def setUp(self):
        # Both Git and the checker must use only the disposable repository.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        folder = tempfile.TemporaryDirectory(prefix="document-limits-")
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "work"
        self.root.mkdir()
        self.git("init", "-q", "-b", "trunk")
        self.settings = {"main": "trunk", "default": 5, "advice": ADVICE}
        self.configure()

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-c", "user.name=Writer", "-c", "user.email=test@example.invalid",
             *args], cwd=self.root, env=self.env, text=True, stderr=subprocess.PIPE).strip()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def configure(self, **changes):
        self.settings.update(changes)
        self.write("rules.json", json.dumps(self.settings))

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "Write")
        return self.git("rev-parse", "HEAD")

    def check(self, code=0, *args):
        output = self.run_checker(code, "--settings", "rules.json", *args)
        if code == 1:
            self.assertTrue(output.strip().endswith(ADVICE), output)
        return output

    def run_checker(self, code, *args):
        result = subprocess.run(
            [sys.executable, str(CHECKER), *args],
            capture_output=True, cwd=self.root, env=self.env, text=True)
        output = result.stdout + result.stderr
        self.assertNotIn("Traceback", output)
        self.assertEqual(result.returncode, code, output)
        return output

    def test_bundled_defaults_need_no_project_paths_or_settings_file(self):
        self.write("notes.md", "Early returns are free.")
        self.commit()
        self.run_checker(0)
        self.write("notes.md", words(2001))
        out = self.run_checker(0)
        self.assertIn("Advice: notes.md", out)
        self.assertNotIn("Failed:", out)
        # Explicit settings still enforce the same limit.
        self.run_checker(1, "--settings", SCRIPTS / "doc_limits.json", "--base", "HEAD")

    def test_defaults_skip_new_file_demands_but_notice_long_new_files(self):
        self.commit()
        self.write("new.md", "Short.")
        self.write("long.md", words(2002))
        out = self.run_checker(0, "--base", "HEAD")
        self.assertNotIn("new.md", out)
        self.assertNotIn("Give new document", out)
        self.assertIn("Advice: long.md", out)
        self.run_checker(2, "--base", "absent")

    def test_defaults_say_when_all_documents_together_did_not_grow(self):
        self.write("rules.md", words(1500))
        self.write("guide.md", words(5000))
        self.commit()
        for rules, guide, grew in ((1000, 5500, False), (1000, 5400, False), (1000, 5501, True), (1500, 5001, True)):
            with self.subTest(rules=rules, guide=guide):
                self.write("rules.md", words(rules))
                self.write("guide.md", words(guide, "blue"))
                out = self.run_checker(0, "--base", "HEAD")
                self.assertIn("Advice: guide.md", out)
                same = f"All documents together did not grow: 6500 words before, {rules + guide} now. " \
                       "Text that only moved needs no cut, but this check cannot tell moved text from new."
                self.assertEqual(same in out, not grew, out)
                self.assertEqual(out.count("All documents together"), 1, out)
        self.write("guide.md", words(5000))
        self.assertNotIn("together did not grow", self.run_checker(0, "--base", "HEAD"))
        # A project's own limits hold, and say nothing of it.
        self.write("rules.md", words(1000))
        self.write("guide.md", words(5500))
        out = self.run_checker(1, "--settings", SCRIPTS / "doc_limits.json", "--base", "HEAD")
        self.assertNotIn("together did not grow", out)

    def test_every_run_counts_all_documents_together_once(self):
        self.configure(free={"minutes/": "Keep the minutes."}, documents={"new.md": 9})
        self.write("minutes/may.md", words(20))
        self.write("notes.md", words(4))
        self.write("gone.md", words(3))
        self.write("new.md", "")
        self.commit()
        total = "All documents together: 27 words before, {} now.\n"
        self.assertIn(total.format(27), self.check())
        (self.root / "gone.md").unlink()
        self.write("new.md", words(2))
        self.assertIn(total.format(26), self.check())
        self.write("notes.md", words(6))
        self.assertIn(total.format(28), self.check(1))
        self.write("minutes/may.md", words(1))
        for args in ((), ("--settings", "rules.json")):
            self.assertEqual(self.run_checker(1 if args else 0, *args).count("All documents together"), 1)

    def test_the_last_line_speaks_of_whole_documents_beside_a_refused_entry(self):
        self.configure(entries={"list.md": 5}, documents={"list.md": 999})
        self.write("list.md", "")
        self.commit()
        self.write("list.md", item(6))
        output = self.check(1)
        self.assertIn("No document as a whole is over its limit.\n", output)
        self.assertNotIn("0 documents", output)

    def test_one_word_is_no_plural(self):
        self.configure(entries={"list.md": 1}, documents={"list.md": 999})
        self.write("list.md", item(2))
        self.commit()
        output = self.check()
        self.assertIn("list.md: 1 entry over its limit of 1 word, at line 1.\n", output)
        self.assertIn("All documents together: 2 words before, 2 now.\n", output)
        self.write("list.md", "One.")
        self.commit()
        self.assertIn("All documents together: 1 word before, 1 now.\n", self.check())
        self.configure(only_warn={"list.md": "Keep all requests."})
        self.write("list.md", "")
        self.commit()
        self.write("list.md", "Pending.")
        self.assertIn("list.md grew from 0 to 1 word. Keep all requests.\n", self.check())

    def test_example_counts_the_whole_handbook_and_allows_new_requests(self):
        settings = SCRIPTS / "doc_limits.example.json"
        self.write("handbook/loans.md", "Keep all receipts.")
        self.write("handbook/returns.md", "Return books.")
        self.write("requests.md", "")
        self.write("minutes/first.md", "Opening meeting.")
        self.commit()
        args = ("--settings", settings, "--base", "HEAD")
        self.write("requests.md", "- Extend loans.\n")
        self.assertIn("Warning:", self.run_checker(0, *args))
        self.write("handbook/returns.md", "Return books promptly.")
        self.assertIn("Handbook", self.run_checker(1, *args))
        self.write("handbook/loans.md", "Keep receipts.")
        self.run_checker(0, *args)

    def test_under_at_and_over_the_limit_longer_same_and_shorter(self):
        for before, after in ((3, 4), (4, 4), (5, 4), (4, 5), (5, 5), (6, 5),
                              (5, 6), (6, 6), (7, 6), (3, 8), (7, 8)):
            with self.subTest(before=before, after=after):
                self.write("page.md", words(before))
                self.commit()
                self.write("page.md", words(after))
                excess = {(5, 6): 1, (3, 8): 3, (7, 8): 1}.get((before, after))
                out = self.check(1 if excess else 0)
                if excess:
                    self.assertIn(f"take out {excess} word", out)
                    self.assertIn("page.md", out)

    def test_staged_then_unstaged_text_on_disk_wins(self):
        self.write("page.md", words(4))
        self.commit()
        self.write("page.md", words(6))
        self.git("add", "page.md")
        self.check(1)
        self.write("page.md", "a\tb\nc\u00a0d   e")
        self.check()
        self.write("page.md", words(8))
        self.assertIn("take out 3 words", self.check(1))

    def test_untracked_needs_a_limit_or_free_but_ignored_does_not(self):
        self.write(".gitignore", "skip/\n")
        self.commit()
        self.write("skip/drop.md", words(8))
        self.check()
        self.write("a b/été.MD", words(1))
        self.assertIn("a b/été.MD", self.check(1))
        self.configure(free={"a b/": "A quotation."})
        self.check()
        self.configure(free={}, documents={"a b/été.MD": 1})
        self.check()
        self.write("a b/été.MD", words(2))
        self.assertIn("take out 1 word", self.check(1))

    def test_a_new_document_still_needs_a_limit_when_staged_or_committed(self):
        self.commit()
        self.git("switch", "-qc", "work")
        self.write("new.md", "A word.")
        self.git("add", "new.md")
        self.check(1)
        self.commit()
        self.check(1)

    def group(self, grant=0):
        self.configure(together=[{"name": "Pages", "paths": ["book/"], "granted": grant}])

    def test_moving_text_between_grouped_files_passes_one_more_word_fails(self):
        self.group()
        self.write("book/a.md", "One two three.")
        self.write("book/b.md", "Four.")
        self.commit()
        self.write("book/a.md", "One")
        self.write("book/b.md", "two three. Four.")
        self.check()
        self.write("book/b.md", "two three. Four. Five.")
        out = self.check(1)
        self.assertIn("Pages", out)
        self.assertIn("take out 1 word", out)

    def test_granted_allows_exactly_the_increase_once(self):
        self.group(3)
        self.write("book/a.md", words(1))
        self.commit()
        self.group(5)
        self.write("book/a.md", words(4))
        self.assertIn("take out 1 word", self.check(1))
        self.write("book/a.md", words(3))
        self.check()
        self.commit()
        self.check()
        self.write("book/a.md", words(4))
        self.check(1)

    def test_a_group_follows_a_renamed_file_named_in_its_paths(self):
        self.configure(together=[{"name": "Pages", "paths": ["one.md"], "granted": 0}])
        self.write("one.md", words(8))
        self.commit()
        (self.root / "one.md").rename(self.root / "two.md")
        self.configure(together=[{"name": "Pages", "paths": ["two.md"], "granted": 0}])
        self.check()
        self.write("two.md", words(9))
        self.assertIn("Pages", self.check(1))

    def test_renamed_over_the_limit_unstaged_staged_and_at_a_revision(self):
        self.write("old.md", words(8))
        self.configure(documents={"old.md": 4})
        base = self.commit()
        (self.root / "old.md").rename(self.root / "new.md")
        self.configure(documents={"new.md": 4})
        self.assertNotIn("needs the owner's word", self.check())
        self.git("add", "-A")
        self.check()
        self.write("new.md", words(9))
        self.assertIn("take out 1 word", self.check(1))
        head = self.commit()
        self.write("new.md", words(3))
        self.assertIn("take out 1 word", self.check(1, "--base", base, "--head", head))

    def test_split_gets_only_one_old_allowance_and_the_group_still_counts_both(self):
        self.group()
        self.write("book/old.md", words(8))
        self.commit()
        self.write("book/old.md", words(6))
        self.write("book/new.md", words(2))
        self.assertIn("book/new.md", self.check(1))
        self.configure(documents={"book/new.md": 3})
        self.check()
        self.write("book/new.md", words(3))
        self.assertIn("Pages", self.check(1))

    def test_a_then_b_passes_right_after_either_landing(self):
        self.land_both("a", "b")

    def test_b_then_a_passes_right_after_either_landing(self):
        self.land_both("b", "a")

    def land_both(self, first, last):
        self.group()
        for name in ("a", "b"):
            self.write(f"book/{name}.md", words(9))
        start = self.commit()
        for name in ("a", "b"):
            self.git("switch", "-qc", name, start)
            self.write(f"book/{name}.md", words(7))
            self.commit()
            self.check()
        self.git("switch", "-q", "trunk")
        self.git("merge", "--ff-only", first)
        self.check()
        self.git("switch", "-q", last)
        self.check()
        self.git("merge", "-q", "--no-edit", "trunk")
        self.check()
        self.git("switch", "-q", "trunk")
        self.git("merge", "--ff-only", last)
        self.check()

    def entries(self, text):
        self.configure(default=200, entries={"list.md": 32})
        self.write("list.md", text)
        self.commit()

    def test_entry_at_limit_passes_one_over_fails_even_when_the_file_only_warns(self):
        self.entries("")
        self.configure(default=5, only_warn={"list.md": "Keep a list."})
        self.write("list.md", item(32))
        self.assertIn("warning", self.check().lower())
        self.write("list.md", item(33))
        out = self.check(1)
        self.assertIn("list.md:1", out)
        self.assertIn("take out 1 word", out)

    def test_only_warn_warns_even_under_limit_and_still_counts_in_group(self):
        self.group()
        self.configure(only_warn={"book/a.md": "Keep a list."})
        self.write("book/a.md", "One")
        self.commit()
        self.write("book/a.md", "One two")
        out = self.check(1)
        self.assertIn("warning", out.lower())
        self.assertIn("book/a.md", out)
        self.assertIn("Pages", out)

    def test_long_entry_untouched_moved_reworded_shortened_and_one_word_longer(self):
        long = item(42)
        short = item(5, "blue")
        self.entries(long + short)
        self.check()
        self.write("list.md", short + long)
        self.check()
        self.write("list.md", long.replace("red", "gold", 15) + short)
        self.check()
        self.write("list.md", item(37) + short)
        self.check()
        self.write("list.md", item(43) + short)
        self.assertIn("take out 1 word", self.check(1))

    def test_long_entries_that_may_stay_are_counted_with_their_lines(self):
        self.configure(entries={"list.md": 5, "other.md": 5}, documents={"list.md": 999, "other.md": 999})
        self.write("other.md", item(5) + item(3))
        self.write("list.md", "Before.\n\n" + item(6) + item(5, "blue") + item(7, "green"))
        self.commit()
        output = self.check()
        self.assertIn("list.md: 2 entries over their limit of 5 words, at lines 3, 5.\n", output)
        self.assertNotIn("other.md", output)
        self.write("list.md", item(6))
        self.assertIn("list.md: 1 entry over its limit of 5 words, at line 1.\n", self.check())
        self.write("list.md", item(5))
        self.assertNotIn("list.md", self.check())

    def test_no_more_than_ten_lines_of_long_entries_are_named(self):
        self.configure(entries={"list.md": 5}, documents={"list.md": 999})
        for count, end in ((10, "8, 9, 10."), (11, "8, 9, 10 and more.")):
            with self.subTest(count=count):
                self.write("list.md", item(6) * count)
                self.commit()
                self.assertIn(f"list.md: {count} entries over their limit of 5 words, "
                              f"at lines 1, 2, 3, 4, 5, 6, 7, {end}\n", self.check())

    def test_a_name_the_output_cannot_show_changes_no_result(self):
        self.env["PYTHONIOENCODING"] = "cp1252"
        self.configure(entries={"手順.md": 5}, documents={"手順.md": 999})
        self.write("手順.md", item(6))
        self.commit()
        name = "手順.md".encode("ascii", "backslashreplace").decode()
        self.assertIn(f"{name}: 1 entry over its limit of 5 words, at line 1.", self.check())
        self.write("手順.md", item(7))
        self.assertIn(f"{name}:1 entry: 7 words (was 6, limit 5).", self.check(1))

    def test_another_program_can_run_it_and_catch_its_output(self):
        self.write("notes.md", words(6))
        self.commit()
        caller = ("import contextlib, io, runpy, sys; out = io.StringIO(); "
                  "sys.argv = ['doc_limits.py', '--settings', 'rules.json']\n"
                  "with contextlib.redirect_stdout(out):\n"
                  f"    code = runpy.run_path({str(CHECKER)!r})['main']()\n"
                  "print(code, out.getvalue())")
        result = subprocess.run([sys.executable, "-c", caller], capture_output=True,
                                cwd=self.root, env=self.env, text=True)
        self.assertEqual(result.stdout.strip(), "0 All documents together: 6 words before, 6 now.\n"
                                                "1 document over its limit. It did not grow.", result.stderr)

    def test_a_copy_of_the_script_alone_enforces_a_project_s_limits(self):
        self.write("tools/doc_limits.py", CHECKER.read_text(encoding="utf-8"))
        self.write("notes.md", words(5))
        self.configure()
        self.commit()
        self.write("notes.md", words(6))
        result = subprocess.run([sys.executable, "tools/doc_limits.py", "--settings", "rules.json"],
                                capture_output=True, cwd=self.root, env=self.env, text=True)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("notes.md: 6 words (was 5, limit 5).", result.stdout)

    def test_a_new_entry_cannot_borrow_the_length_of_an_unrelated_one(self):
        self.entries(item(56))
        # Of 40 words after the marker, only a majority identifies a rewrite.
        for shared in (1, 19, 20, 21):
            with self.subTest(shared=shared):
                self.write("list.md", item(41, "blue").replace("blue", "red", shared))
                if shared == 21:
                    self.check()
                else:
                    self.assertIn("take out 9 words", self.check(1))

    def test_a_shorter_entry_needs_to_keep_only_a_majority_of_its_own_words(self):
        self.entries(item(94))
        self.write("list.md", item(33).replace("red", "blue", 15))
        self.check()

    def test_common_words_alone_make_no_rewording(self):
        # Two of three words stand in both, but never beside the same word.
        common = "the of a in is and to it on that".split()

        def text(own, step, start):
            return "- " + " ".join(
                word for at in range(20) for word in
                (common[at % 10], common[(at * step + start) % 10], f"{own}{at}")) + "\n"

        self.entries(text("rain", 3, 1))
        self.write("list.md", text("bread", 7, 2))
        self.assertIn("take out 29 words", self.check(1))
        # A rewording that keeps the first and the last third is still one.
        kept = text("rain", 3, 1).split()
        kept[21:41] = ["new"] * 20
        self.write("list.md", " ".join(kept) + "\n")
        self.check()

    def test_a_rewording_keeps_its_title_or_a_third_of_the_words_beside_each_other(self):
        words = [f"word{at}" for at in range(91)]
        self.entries("- " + " ".join(words) + "\n")
        # The rest has the same words from the last to the first: of 90 pairs
        # one less than the kept words stay.
        for kept, at_start, passes in ((1, False, False), (30, False, False), (31, False, True),
                                       (91, False, True), (10, True, False), (11, True, True)):
            with self.subTest(kept=kept, at_start=at_start):
                rest = words[kept:][::-1]
                # Another marker, so that nothing passes as an entry that only moved.
                self.write("list.md", "* " + " ".join(
                    words[:kept] + rest if at_start else rest + words[:kept]) + "\n")
                if passes:
                    self.check()
                else:
                    self.assertIn("take out 60 words", self.check(1))

    def test_a_kept_title_alone_makes_no_rewording(self):
        self.entries(item(60))
        self.write("list.md", "- " + " ".join(["red"] * 11 + ["blue"] * 48) + "\n")
        self.assertIn("take out 28 words", self.check(1))

    def test_an_entry_that_only_lost_words_is_still_the_same(self):
        self.entries("")
        self.configure(entries={"list.md": 8})
        self.write("list.md", "- Check the dates and confirm the venue, then notify the speakers "
                              "and publish the schedule.\n")
        self.commit()
        self.write("list.md", "- Check dates, confirm venue, notify speakers, publish schedule.\n")
        self.check()
        self.write("list.md", "- Confirm dates, check venue, publish speakers, notify schedule.\n")
        self.assertIn("take out 1 word", self.check(1))

    def test_an_entry_turned_down_leaves_its_length_to_no_other(self):
        self.entries("")
        self.configure(entries={"list.md": 16})
        self.write("list.md", "- As a reader, I want a quieter room so I can study for exams without interruptions.\n")
        self.commit()
        # The first shares more words, the second more of them beside each other.
        both = ["- I need a room where I can study without interruptions as I prepare for exams.\n",
                "- As a reader, I want a renewal reminder so I can return my books on time.\n"]
        for texts in (both, both[::-1]):
            with self.subTest(first=texts[0]):
                self.write("list.md", "".join(texts))
                self.assertIn("take out 1 word", self.check(1))

    def test_links_and_numbers_added_to_short_items_leave_the_entry_the_same(self):
        fields = "name street town country phone language birthday card".split()
        plain, linked, numbered = (
            "- Fields:\n" + "".join(line.format(at, word) for at, word in enumerate(fields, 1))
            for line in ("  - {1}\n", "  - [{1}](fields/{1}.md)\n", "  {0}. {1}\n"))
        for before, after in ((plain, linked), (linked, plain), (plain, numbered), (numbered, plain)):
            with self.subTest(before=before, after=after):
                self.entries("")
                self.configure(entries={"list.md": 9})
                self.write("list.md", before)
                self.commit()
                self.write("list.md", after)
                self.check()

    def test_most_shared_words_wins_and_a_removed_entry_pairs_only_once(self):
        self.entries(item(52, "blue") + item(42))
        self.write("list.md", item(44).replace("red", "blue", 10) + item(51, "blue"))
        self.assertIn("take out 2 words", self.check(1))
        self.write("list.md", item(41) + item(41))
        self.assertIn("take out 9 words", self.check(1))
        self.write("list.md", item(42) + item(33))
        self.check(1)

    def test_moving_a_long_entry_to_another_list_keeps_its_count(self):
        self.configure(default=200, entries={"a.md": 32, "b.md": 32})
        self.write("a.md", item(52))
        self.write("b.md", item(5, "blue"))
        self.commit()
        self.write("a.md", "")
        self.write("b.md", item(5, "blue") + item(52))
        self.check()
        self.write("b.md", item(5, "blue") + item(53))
        self.assertIn("take out 1 word", self.check(1))

    def test_a_list_inside_a_fenced_example_is_not_an_entry(self):
        self.entries("")
        self.write("list.md", "```text\n" + item(33) + "```\n")
        self.check()
        self.write("list.md", "~~~\n" + item(33) + "~~~\n" + item(33))
        self.assertIn("list.md:4", self.check(1))

    def test_nested_items_count_with_parent_blank_lines_and_headings_end_it(self):
        self.entries("")
        self.write("list.md", item(30) + "  - nested\n\nmore\n" +
                   item(32) + "## Next\nmore\n1. short\n* short\n+ short\n")
        self.check()
        self.write("list.md", item(30) + "  - nested item\n")
        self.check(1)

    def test_indented_paragraphs_after_blank_lines_still_count_with_the_item(self):
        self.entries("")
        text = item(18) + "\n  " + words(18) + "\n\n  " + words(18)
        self.write("list.md", text)
        self.assertIn("take out 22 words", self.check(1))
        self.commit()
        self.check()
        self.write("list.md", text + "\nUnindented paragraph.\n")
        self.check()
        self.write("list.md", text + "\n  blue\n")
        self.assertIn("take out 1 word", self.check(1))

    def test_each_loosening_names_old_and_new_and_needs_the_owners_word(self):
        self.group()
        self.configure(documents={"one.md": 3}, entries={"two.md": 8})
        for name in ("one.md", "two.md", "book/a.md", "quote.md"):
            self.write(name, "Text")
        self.commit()
        self.write("new.md", "New")
        self.group(2)
        self.configure(default=7, documents={"one.md": 4, "new.md": 9},
                       entries={"two.md": 10}, only_warn={"two.md": "Temporary"},
                       free={"quote.md": "A quotation."})
        warnings = [line for line in self.check().splitlines() if "needs the owner's word" in line]
        for change in (("default", "5", "7"), ("one.md", "3", "4"), ("new.md", "new", "9"),
                       ("two.md", "8", "10"), ("Pages", "0", "2"),
                       ("two.md", "only_warn"), ("quote.md", "free")):
            with self.subTest(change=change):
                self.assertTrue(any(all(word in line for word in change) for line in warnings),
                                warnings)
        self.assertEqual(len(warnings), 7)

    def test_removing_a_stricter_limit_warns_but_tightening_does_not(self):
        self.write("page.md", "Text")
        self.configure(documents={"page.md": 2}, entries={"page.md": 5})
        self.commit()
        self.configure(default=4, documents={"page.md": 1}, entries={"page.md": 4})
        self.assertNotIn("needs the owner's word", self.check())
        self.configure(documents={}, entries={})
        self.assertEqual(self.check().count("needs the owner's word"), 2)

    def test_removing_a_group_or_narrowing_its_paths_warns(self):
        self.group()
        self.write("book/a.md", "One.")
        self.write("book/b.md", "Two.")
        self.commit()
        for paths, new in (([], "removed"), (["book/a.md"], "book/a.md")):
            with self.subTest(paths=paths):
                self.configure(together=[{"name": "Pages", "paths": paths, "granted": 0}]
                               if paths else [])
                out = self.check()
                for phrase in ("Pages", "book/", new, "needs the owner's word"):
                    self.assertIn(phrase, out)

    def test_a_broader_group_and_reordered_paths_do_not_warn(self):
        self.write("book/a.md", "One.")
        self.write("book/b.md", "Two.")
        self.configure(together=[{"name": "Pages", "paths": ["book/a.md", "book/b.md"],
                                  "granted": 0}])
        self.commit()
        for paths in (["book/b.md", "book/a.md"], ["book/"]):
            self.configure(together=[{"name": "Pages", "paths": paths, "granted": 0}])
            self.assertNotIn("needs the owner's word", self.check())

    def test_changing_main_warns_even_with_an_explicit_base(self):
        base = self.commit()
        self.git("branch", "alternate")
        self.configure(main="alternate")
        out = self.check(0, "--base", base)
        for phrase in ("main", "trunk", "alternate", "needs the owner's word"):
            self.assertIn(phrase, out)

    def test_new_and_moved_documents_in_an_existing_free_folder_warn_by_name(self):
        self.configure(free={"quotes/": "Exact quotations."})
        self.write("quotes/old.md", "Old quote.")
        self.write("page.md", words(10))
        self.commit()
        (self.root / "page.md").rename(self.root / "quotes/moved.md")
        self.write("quotes/new.md", words(7, "blue"))
        out = self.check()
        self.assertNotIn("quotes/old.md", out)
        for path, was in (("quotes/new.md", "new document"), ("quotes/moved.md", "page.md")):
            with self.subTest(path=path):
                self.assertTrue(any(all(s in line for s in (path, was, "free",
                                                            "needs the owner's word"))
                                    for line in out.splitlines()), out)

    def test_no_settings_at_base_means_no_loosening(self):
        (self.root / "rules.json").rename(self.root / "elsewhere.json")
        self.write("page.md", words(7))
        self.commit()
        self.configure(default=10, only_warn={"page.md": "A record."})
        self.assertNotIn("needs the owner's word", self.check())

    def test_head_reads_its_own_settings_and_base_reads_the_previous_ones(self):
        self.write("page.md", words(4))
        base = self.commit()
        self.configure(default=7)
        self.write("page.md", words(7))
        head = self.commit()
        self.configure(default=3)
        out = self.check(0, "--base", base, "--head", head)
        self.assertIn("5 to 7", out)
        self.assertIn("needs the owner's word", out)

    def test_unknown_malformed_and_unmatched_settings_fail(self):
        self.write("page.md", "Text")
        self.commit()
        group = {"name": "Book", "granted": 1, "paths": ["page.md"]}
        for changes in ({"wrong": 1}, {"default": True}, {"default": -2},
                        {"entries": {"page.md": 1.5}}, {"documents": {"gone.md": 2}},
                        {"entries": {"gone.md": 2}}, {"only_warn": {"gone.md": "A record"}},
                        {"free": {"gone/": "Quotes"}}, {"together": [dict(group, grants=3)]},
                        {"together": [dict(group, paths=["page.md", "missing/"])]},
                        {"together": [dict(group, granted=-1)]}, {"together": [group, group]}):
            with self.subTest(changes=changes):
                self.write("rules.json", json.dumps({**self.settings, **changes}))
                self.check(1)
        self.write("rules.json", "{")
        self.assertIn("rules.json", self.check(2))

    def test_no_merge_base_or_bad_explicit_revision_never_passes(self):
        self.commit()
        self.configure(main="absent")
        self.assertIn("base", self.check(2).lower())
        self.check(2, "--base", "absent")
        self.check(2, "--base", "HEAD", "--head", "absent")
        self.assertIn("base", self.check(2, "--removed").lower())

    def test_unreadable_document_is_named_and_never_treated_as_empty(self):
        self.write("page.md", "Text")
        self.commit()
        (self.root / "page.md").write_bytes(b"\xff")
        self.assertIn("page.md", self.check(2))
        self.assertIn("page.md", self.check(2, "--removed"))

    def test_can_repair_a_stale_path_but_still_compare_limits(self):
        self.configure(documents={"gone.md": 7})
        self.write("page.md", "One.")
        self.commit()
        self.check(1)
        self.configure(documents={}, default=7)
        self.assertIn("5 to 7", self.check())
        self.write("page.md", words(8))
        self.assertIn("take out 1 word", self.check(1))

    def test_can_repair_non_utf8_without_losing_the_previous_count(self):
        (self.root / "page.md").write_bytes(b"One two three four five six.\xff")
        base = self.commit()
        self.write("page.md", words(6))
        self.check()
        self.write("page.md", words(7))
        head = self.commit()
        self.assertIn("take out 1 word", self.check(1, "--base", base, "--head", head))
        self.assertIn("six.", self.check(0, "--base", base, "--removed"))

    def test_can_repair_settings_encoding_but_keep_previous_limits(self):
        (self.root / "rules.json").write_bytes(
            b'{"main":"trunk","default":4,"advice":"caf\xe9"}')
        base = self.commit()
        self.assertIn("rules.json", self.check(2))
        self.configure(default=6)
        self.assertIn("4 to 6", self.check(0, "--base", base))

    def test_can_repair_a_broken_link(self):
        (self.root / "alias.md").symlink_to("page.md")
        base = self.commit()
        self.assertIn("alias.md", self.check(2))
        self.write("page.md", "New target.")
        self.configure(documents={"page.md": 3})
        self.check()
        head = self.commit()
        self.check(0, "--base", base, "--head", head)

    def test_free_archive_accepts_other_encodings_but_still_counts_in_a_group(self):
        self.configure(free={"book/": "Keep the originals."})
        self.group()
        self.write("book/page.md", "One")
        base = self.commit()
        (self.root / "book/page.md").write_bytes(b"caf\xe9")
        self.check()
        (self.root / "book/page.md").write_bytes(b"caf\xe9 noir")
        head = self.commit()
        self.assertIn("Pages", self.check(1, "--base", base, "--head", head))

    def test_internal_document_links_count_only_the_target_on_disk_and_in_git(self):
        self.write("page.md", words(5))
        self.write("notes/index.txt", "Notes")
        base = self.commit()
        (self.root / "alias.md").symlink_to("page.md")
        (self.root / "via.md").symlink_to("notes/../page.md")
        (self.root / "book").mkdir()
        (self.root / "book/alias.md").symlink_to("../alias.md")
        self.check()
        head = self.commit()
        self.check(0, "--base", base, "--head", head)
        self.write("page.md", words(6))
        out = self.check(1)
        self.assertIn("page.md", out)
        self.assertNotIn("alias.md", out)

    def test_link_cannot_walk_through_a_missing_directory_or_a_file(self):
        self.write("page.md", "One.")
        self.commit()
        for target in ("missing/../page.md", "page.md/../page.md", "page.md/"):
            for committed in (False, True):
                with self.subTest(target=target, committed=committed):
                    link = self.root / "alias.md"
                    link.symlink_to(target)
                    args = ("--head", self.commit()) if committed else ()
                    try:
                        self.assertIn("alias.md", self.check(2, *args))
                    finally:
                        link.unlink()
                        if committed:
                            self.commit()

    def test_link_resolves_a_directory_alias_before_going_up_one_level(self):
        self.write("notes/index.txt", "Notes")
        self.write("page.md", "One.")
        base = self.commit()
        (self.root / "linked").symlink_to("notes", target_is_directory=True)
        (self.root / "alias.md").symlink_to("linked/../page.md")
        self.check()
        head = self.commit()
        (self.root / "linked").unlink()
        self.assertIn("alias.md", self.check(2))
        self.check(0, "--base", base, "--head", head)

    def test_a_link_to_anything_but_a_repository_document_fails_on_disk_and_in_git(self):
        self.write("notes.txt", "Plain text.")
        self.write("page.md", "One.")
        self.commit()
        outside = self.root.parent / "outside.md"
        outside.write_text("Outside.", encoding="utf-8")
        for index, target in enumerate(("notes.txt", "missing.md", "../outside.md",
                                        "cycle.md", str(outside))):
            name = "cycle.md" if target == "cycle.md" else f"link{index}.md"
            with self.subTest(target=target):
                link = self.root / name
                link.symlink_to(target)
                self.assertIn(name, self.check(2))
                head = self.commit()
                self.assertIn(name, self.check(2, "--head", head))
                link.unlink()
                self.commit()

    def test_removed_prints_only_the_deleted_table_row(self):
        for edge in ("|", ""):
            with self.subTest(edge=edge):
                rows = [f"{edge} {row} {edge}\n" for row in
                        ("Color | Count", "--- | ---", "Blue | Two", "Red | Three", "Gold | Four")]
                self.write("colors.md", "".join(rows))
                self.commit()
                self.write("colors.md", "".join(rows[:3] + rows[4:]))
                out = self.check(0, "--removed")
                self.assertIn("Red", out)
                self.assertIn("Three", out)
                for kept in ("Color", "Blue", "Gold", "---"):
                    self.assertNotIn(kept, out)

    def test_removed_lists_reworded_and_deleted_sentences_but_never_moved_text(self):
        self.configure(free={"quotes/": "Exact quotes."})
        self.write("page.md", "# Rules\n\n- Leave **this** here. Take the long way!\n"
                   "- Keep [every word](url)\non file.\n")
        self.write("gone.md", "Only this?\n")
        self.write("quotes/a.md", "Old quote.")
        self.commit()
        self.write("page.md", "Take the short way!")
        (self.root / "gone.md").unlink()
        self.write("quotes/a.md", "Leave this here.\nKeep `every word` on file.")
        out = self.check(0, "--removed")
        for text in ("page.md", "gone.md", "Take the long way!", "Only this?"):
            self.assertIn(text, out)
        for text in ("Leave", "Keep", "Old quote", "short", "warning"):
            self.assertNotIn(text, out)

    def test_removed_keeps_literal_wildcards_and_handles_a_stale_setting(self):
        self.configure(documents={"old.md": 30})
        self.write("old.md", "Use `examples/*.md`. Read _each_ example.\n")
        self.commit()
        (self.root / "old.md").unlink()
        self.write("new.md", "# Examples\nRead each example.\n")
        self.check(1)
        out = self.check(0, "--removed")
        self.assertIn("Use examples/*.md.", out)
        self.assertNotIn("Read", out)


if __name__ == "__main__":
    unittest.main()
