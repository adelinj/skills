---
name: implement-and-verify
description: Carry a fix, feature or refactor from request to checked hand-off, using the project's own commands and rules. Use when asked to change code or behavior in a repository. Skip for questions, advice and review-only requests.
metadata: {version: "0.6.0"}
---
# Implement and verify a change

Follow these steps in order; in a small change a step can take one line. The
user's request and the project's rules win over this skill.

## 1. Read the project's guidance

Read the project's guidance (such as `AGENTS.md`, `CLAUDE.md`, README, build
files, CI) for its start, fast checks, review, full check, owners, code limits,
landing, after landing, open issues. Say at the first hand-off which it omits;
how to land and where open issues go is then for the user to say.

## 2. Start

- State the outcome and what must stay unchanged, such as loading saved data.
- Check local edits, the target branch and parallel work for overlap at the
  start, after a pause and before the full check; first bring in what landed, if
  allowed. If the change already exists, verify it and do only what remains.
- Never discard or overwrite someone else's work, and ask before changing what
  others own, such as a shared schema, a contract or a deployment.

## 3. List what the change touches

Before editing, list for tests and review all that calls the code you change, or
reads, writes, compares, copies, restores or shows the same data or behavior,
documents too. Then search the project's open issues for these files, and repair
a [small one](small-issues.md) in the place you change along with it.

## 4. Test first

- **Bug:** write a test that fails with the wrong result the person reported, at
  the lowest level that still shows it, and keep it.
- **Every change:** have tests cover its result and what must stay unchanged.
- **Combinations:** count them. Few: test every one in a table. Many: also
  compare the code with a simple, separate model, at random and at the edges.
- **Open-ended input,** such as free text: only complete forms you list trigger
  the action, the rest gets a safe outcome; name both at hand-off. Test a listed
  form, a refusal, mixed wording and an unrelated text.
- **Tests that can fail:** take expected values from request or example, never
  computed as the code does. See each new test fail once, for the right reason.
- **No test practical:** say why and check the behavior directly.

## 5. Change

Fix the cause with the smallest change, everywhere your list shows the defect.

- **Reuse first.** One rule or calculation has one home that every place reads,
  and a test that they agree. Code that only looks alike can stay apart.
- **One job each.** Extract a distinct responsibility rather than grow a long
  function; never split only to meet a number, or add a layer for later.
- **Keep the contract.** What a function accepts and how it fails stay put.
- **Clean up only what you changed;** report a larger clean-up at hand-off.
- **Approach proved wrong?** Recommend another; pause only what depends on it.

## 6. Check early

Run the fast checks before the review and the full check. Never weaken a check,
raise a limit or update an expected result only to make it pass.

## 7. Review

- Brief an independent reviewer with [reviewer-brief.md](reviewer-brief.md) for
  every change to code, tests or configuration, however small, unless the
  project exempts it. Text that steers a program or an agent, such as a prompt,
  counts as code; other documents and comments you review yourself. If you can
  start no reviewer, do that too, say so, and ask before you land.
- Confirm each finding, with a failing test where possible. Repair all confirmed
  ones of the first look in this change; after it, the serious at once and the
  small in one [closing round](reviewer-brief.md). Older ones stay open.
- Check each repair, also of a failed check, against steps 2 and 3, and have it
  read too: hand off no unreviewed code but added tests.
- If two repairs of the same behavior fail, break something or miss a case, stop
  patching. Take out what fails, with its tests, and say so. Question the cause,
  list every state or path, and let the user choose the approach.

## 8. Full check

Run the project's full check for this kind of change on the final version, and
read its own result, not a wrapper's or a notification's. Without one, run its
tests and linters, and slower tests (a real database, messaging) when the change
depends on them. Before you land or hand off, run a visible change on realistic
data and look at everything it can alter beside the version before it. Repeat
what a later edit affects, also the review if code or configuration changed.

## 9. Land and hand off

- **Note** what stays open, before you commit, in the place the guidance
  [names](small-issues.md). If it names none, write nowhere, not even in a list
  you find; propose that list, or else `docs/open-issues.md`, and ask.
- **Land** (commit, push, merge, publish, install) only as project or user
  allows, only this change's edits, only what passed. If neither does, ask how
  to land. Do later steps once it is in; remove only what you or reviewers left.
- **Report** briefly what changed, the version checked, its result, who reviewed
  it, what they found, what was not checked or seen, decisions needed, how many
  small issues are open since when. From five or two weeks, offer a repair.
