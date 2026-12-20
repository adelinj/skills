# Reviewer brief

What to give an independent reviewer in step 7. Send facts, never conclusions:
leave out what you think is correct and what you already checked and found fine.

Start a new reviewer for each change you land or hand off, with none of your
conversation. A fork of your session carries your conclusions, and a reviewer
kept from an earlier change carries its own verdicts on that one. Only fixes to
its own findings go back to the same reviewer.

## Send

- **The request** in the person's words, and what must stay unchanged.
- **The rules** that apply, as paths and section names.
- **The change:** where it is, its base and commits, and the command that shows
  the diff.
- **The list from step 3:** every other place that reads, writes, compares,
  copies, restores or shows what the change touches. Ask for each to be checked.
- **Limits:** change no file in the checkout under review, keep scratch files in
  one named folder and remove it at the end, and which checks to run or leave
  alone.

## Ask for

- Defects first, above all in cases the tests skip: empty, unusual or very large
  inputs, failing reads, time zones and clock changes, two actions at once,
  restore and import.
- Tests that cannot fail: expected values computed the way the code computes
  them, or a test that still passes with the change undone. Where a test looks
  weak, break the code on purpose in a separate worktree or copy, never in the
  checkout under review, and see whether it fails.
- Places in the list from step 3 that the change missed or that now disagree.
- Repeated logic, mixed responsibilities, misleading names, and anything the
  change does not need.
- For each finding: its severity (bug, test gap, wording, nit), a concrete input
  or file and line, and whether running something confirmed it.
- A plain statement if nothing was found.

## After the report

Confirm each finding before fixing it. Send a fix that changes more than its
finding back to the same reviewer, with only the new diff; the next change gets
a new reviewer.
