---
name: implement-and-verify
description: Carry a fix, feature or refactor from request to checked hand-off, using the project's own commands and rules. Use when asked to change code or behavior in a repository. Skip for questions, advice and review-only requests.
metadata: {version: "0.4.10"}
---
# Implement and verify a change

Follow these steps in order; in a small change a step can take one line. The
user's request and the project's rules win over this skill.

## 1. Read the project's guidance

Read the project's guidance (such as `AGENTS.md`, `CLAUDE.md`, README, build
files, CI) for its start, fast checks, review, full check, owners, code limits,
landing, after landing, open issues; say at the first hand-off which it omits.

## 2. Start

- State the outcome and what must stay unchanged, such as loading saved data.
- Check local edits, the target branch and parallel work for overlap at the
  start, after a pause and before the full check; first bring in what landed, if
  allowed. If the change already exists, verify it and do only what remains.
- Never discard or overwrite someone else's work, and ask before changing what
  others own, such as a shared schema, a contract or a deployment.

## 3. List what the change touches

Before editing, list what calls the code you change, and everything else that
reads, writes, compares, copies, restores or shows the same data or behavior,
including documents. Keep the list: the tests and the review use it.

## 4. Test first

- **Bug:** write a test that fails with the wrong result the person reported, at
  the lowest level that still shows it, and keep it.
- **Every change:** have tests cover its result and what must stay unchanged.
- **Combinations:** when they are few, count them and test every one in a table.
  When many interact, also compare the code with a simple, separate model in
  random cases and at the edges where an answer changes.
- **Tests that can fail:** take expected values from the request or a worked
  example, never computed as the code does, and watch each new test fail once.
- **No test practical:** say why and check the behavior directly.

## 5. Change

Fix the cause with the smallest change that solves it, and go through the list
from step 3 for the same defect elsewhere.

- **Reuse first.** Look for code that already does the job. One rule or
  calculation has one home: every place that shows the fact reads it there, and
  a test checks that they agree. Code that only looks alike can stay apart.
- **One job each.** Extract a distinct responsibility into a named function or
  class rather than growing a long one; never split only to meet a number.
- **Nothing speculative.** Add a layer or option only for a need you can show.
- **Keep the contract.** What a function accepts and how it fails stay put.
- **Open-ended input.** New or fixed code that interprets it, such as free text,
  accepts only forms you list; the rest gets a safe outcome, named at hand-off.
- **Clean up only what you changed;** report a larger clean-up at hand-off.
- **New evidence.** If it contradicts the agreed approach, recommend another and
  pause only the work that depends on it.

## 6. Check early

Run the fast checks before the review and the full check. Never weaken a check,
raise a limit or update an expected result only to make it pass.

## 7. Review

- Brief an independent reviewer with [reviewer-brief.md](reviewer-brief.md),
  never with your conclusions, for every change to code, tests or configuration
  however small, unless the project exempts it. Review a change to documents or
  comments alone yourself. Say at hand-off how the change was reviewed.
- Look for what the brief asks for, above all defects in cases the tests skip.
- Confirm each finding, with a failing test where possible, before repairing it.
  Check each repair, also of a failed check, against steps 2 and 3 and have the
  first or a new reviewer read it: hand off no unreviewed code but added tests.
- If two repairs of the same behavior fail, break something or miss a case, stop
  patching. Take out what fails, with its tests, so the rest passes review and
  the full check; if nothing is left, say so. Question the cause, list every
  state or path, and let the user choose the approach to test against that list.
- Before the full check, fix every confirmed problem with this change. Report
  older ones at hand-off; record or file them only as the project or user asks.
- When a confirmed mistake could recur, propose a check if it is mechanical, or
  else a reviewer rule, extending an existing one; add it once the user agrees.

## 8. Full check

Run the project's full check for this kind of change on the final version, and
read its own result, not a wrapper's or a notification's. Without one, run its
tests and linters, and slower tests (a real database, messaging) when the change
depends on them. Before you land or hand off, run a visible change on realistic
data and look at everything it can alter beside the version before it. Repeat
any check or look that a later edit affects, and the review if code changed.

## 9. Land and hand off

- Commit, push, merge, publish or install only as the project or user allows;
  else ask how to land. Do the steps after landing; remove only what you or your
  reviewers left. Report briefly what changed, the version checked, its result,
  what the review found, what was not checked or seen, and any decision needed.
