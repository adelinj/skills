---
name: implement-and-verify
description: Carry a fix, feature or refactor from request to checked hand-off, using the project's own commands and rules. Use when asked to change code or behavior in a repository. Skip for questions, advice and review-only requests.
---

# Implement and verify a change

Follow these steps in order; in a small change a step can take one line. The
user's request and the project's rules win over this skill.

## 1. Read the project facts

Find the **Project Facts** in `AGENTS.md` or `CLAUDE.md`: start, fast checks,
review, full check, code limits, land, after landing, open issues. Look for a
missing one in the README, build files or CI; say at hand-off what you assumed.

## 2. Start

- State the outcome and what must stay unchanged.
- Check local edits, the target branch and parallel work for overlap at the
  start, after a pause and before the full check. If the change already exists,
  verify it and do only what remains.
- Never discard or overwrite someone else's work.

## 3. List what the change touches

Before editing, search for everything that reads, writes, compares, copies,
restores or shows the same data or behavior, including documents. Keep the
list: the tests and the review use it.

## 4. Test first

- **Bug:** write a test that fails with the person's exact symptom, and keep it.
- **Feature:** test the result the person asked for.
- **Refactor:** make sure tests cover what must not change.
- **Many combinations:** where a rule combines several settings, also compare
  the code with a simple, separate model of the rule in many random cases.
- **Tests that can fail:** take expected values from the request or a worked
  example, never computed as the code does, and watch each new test fail once.

If a test is not practical, say why and check the behavior directly.

## 5. Change

Fix the cause with the smallest change that solves it, and go through the list
from step 3 for the same defect elsewhere.

- **Reuse first.** Look for code that already does the job. One rule or
  calculation has one home: every place that shows the fact reads it there, and
  a test checks that they agree. Code that only looks alike can stay apart.
- **One job each.** Put new logic in its own clearly named function or class,
  not one already long, split by responsibility and never only to meet a number.
- **Nothing speculative.** Add a layer or an option for a second real use or a
  problem you can show now, not for one you expect.
- **Keep the contract.** What a function accepts and how it fails stay the same
  unless the change is about that.
- **Clean up separately.** Once tests pass, tidy what you changed. A larger
  clean-up is its own change or a recorded open issue.

If evidence contradicts the agreed approach, recommend an alternative and pause
only the work that depends on it.

## 6. Check early

Run the fast checks before the review and the full check. Never weaken a check,
raise a limit or update an expected result only to make it pass.

## 7. Review

- Give an independent reviewer the request, the rules, the diff and the list
  from step 3, but not your conclusions, when the project requires it, a mistake
  could lose data, or the change alters behavior that more than one place shows
  or decides, using [reviewer-brief.md](reviewer-brief.md). Otherwise review the
  whole diff yourself. If no reviewer is available, say so at hand-off.
- Look for defects, above all in cases the tests skip, and for repeated logic,
  mixed responsibilities, misleading names and what the change does not need.
- Confirm each finding before fixing it, with a failing test where possible.
  Review again a fix that changes more than its finding.
- If a second fix to the same behavior fails, breaks something else or leaves
  another case uncovered, stop patching. Question the cause, list every state or
  path, and test a new approach against that list.
- Before the full check, fix every confirmed problem in this change and record
  the others where the project keeps open issues.
- When a confirmed mistake could recur, propose an automatic check if it is
  mechanical, or else a rule for reviewers, extending an existing one where it
  fits; add it only if the user agrees.

## 8. Full check

Run it on the final version and read its own result, not a wrapper's or a
notification's. After a later edit, repeat the affected checks and, where the
project requires it, the full check. Review again if the edit changes behavior.

## 9. Land and hand off

- Commit, push, merge, publish or install only as the project facts or the user
  allow.
- Do the steps after landing, and clean up only your own files and processes.
- Report briefly what changed, the version checked and its result, what the
  review found, what was not checked, and any decision needed.
