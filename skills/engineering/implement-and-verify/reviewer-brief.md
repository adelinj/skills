# Reviewer brief

What to give an independent reviewer in step 7. Send facts, never conclusions:
leave out what you think is correct and what you already checked and found fine.

Start a new reviewer for each change you land or hand off, with none of your
conversation. A fork of your session carries your conclusions, and a reviewer
kept from an earlier change carries its own verdicts on that one. Only
repairs within the same change go back to the same reviewer, or to a new one
when you cannot reach it.

## Send

- **The request** in the person's words, and what must stay unchanged: each
  point with the name of the test meant to show it, or "no test". If the change
  could break a point that has no test and one is practical, add it before the
  review and break the code once to see it fail.
- **The rules** that apply, as paths and section names.
- **The change:** where it is, its base and commits, and the command that shows
  the diff.
- **The list from step 3:** every other place that reads, writes, compares,
  copies, restores or shows what the change touches. Ask for each to be checked.
- **Limits:** change no file in the checkout under review; keep scratch files,
  copies and worktrees in one new folder, written out as a full path without a
  variable, and remove it at the end; and which checks to run or leave alone.
  Put that folder in your own temporary folder if the reviewer can write there,
  otherwise elsewhere outside the checkout.

## Ask for

- Defects first, above all in cases the tests skip: empty, unusual or very large
  inputs, failing reads, time zones and clock changes, two actions at once,
  restore and import, and data shown or exported to someone who should not see
  it.
- Each point that must stay unchanged: look for a case where the change breaks
  it, also where a test is named.
- Tests that cannot fail: expected values computed the way the code computes
  them, or a test of the new result that still passes with the change undone.
  Where a test looks weak, break the code on purpose in a separate worktree or
  copy, never in the checkout under review, and see whether it fails.
- Places in the list from step 3 that the change missed or that now disagree.
- Repeated logic, mixed responsibilities, misleading names, and anything the
  change does not need.
- For each finding: its severity (bug, test gap, wording, nit), a concrete input
  or file and line, and whether running something confirmed it.
- A plain statement if nothing was found.

## After the report

Confirm each finding before fixing it. Send every repair back to the same
reviewer, unless it only adds tests or edits documents, with only the new diff,
what else it touches and what must stay unchanged: a repair often breaks a case
the first version had right. If you cannot reach that reviewer, brief a new one
on the whole change. Go on until a reviewer has read the code you hand off;
report a late nit rather than repair it. The next change gets a new reviewer.

At hand-off, look for each reviewer's folder and remove what is left, since a
reviewer can stop early or be refused: first any worktree in it, through version
control and without keeping its edits, then the folder. If you are refused too,
report it.
