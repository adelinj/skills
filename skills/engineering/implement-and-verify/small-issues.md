# Small issues

How a problem that this change leaves open is found and repaired later. Small
is what the [reviewer brief](reviewer-brief.md#ask-for) does not call serious.

## Before you change code (step 3)

Search the project's open issues for the files on your list. Repair a small one
with this change if you change that place anyway and its repair fits the
request, needs no decision and has no owner. It then counts as part of the
change: test it, name it in the brief, and delete its line when the change
lands. Leave the others.

## Note what stays open (steps 7 and 9)

Write each small one where the project keeps its open issues, on a plain line of
its own or as the first line of an issue in a tracker:

`Small issue: src/report.py; since: 2026-03-03; problem: a month without orders prints an empty line; keep: the footer`

Keep these fields in this order, with no `;` in a value: the files, so a search
finds the line; an example of what is wrong; what the repair must not break. A
serious older problem, a large one or one that needs a decision goes there too,
as the project writes its other issues.

**No place named?** List them in the hand-off, and ask once where they should
go, with a proposal: the tracker the project uses, or `docs/open-issues.md`.
Create nothing before the answer. Then write it into the project's guidance as
`Open issues`, also when the user wants none kept, so nobody asks again.

## Offer a clean-up (step 9)

Count the lines that start with `Small issue:` and say at hand-off how many are
open and how old the oldest is. From five on, or when the oldest is two weeks
old, offer one change that clears them, unless the project sets other limits.
Start it only when the user or the project allows. It goes through all steps
once: one review, one full check.
