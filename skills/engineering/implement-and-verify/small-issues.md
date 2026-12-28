# Small issues

A problem is small when the [reviewer brief](reviewer-brief.md#ask-for) does not
call it serious.

## Before you change code (step 3)

Search the project's open issues for the files you change and the others on your
list. Repair a small one with this change if you change that place anyway, and
its repair fits the request, needs no decision and has no owner. It is then part
of the change: test it, name it in the brief, and take its line out with the
change, or once that has landed if Git does not track the list. Leave the
others; at hand-off, name those in the files you changed, and why you left them.

## Report and note what stays open (steps 7 and 9)

Name at hand-off each problem you found and leave open, older ones too. Write
each small one where the guidance keeps open issues, on a plain line of its own
or as the first line of an issue in a tracker:

`Small issue: src/report.py; since: 2026-03-03; problem: a month without orders prints an empty line; keep: the footer`

Keep these fields in this order, with no `;` in a value: the files, so a search
finds the line; the day it was found, which stays; an example of what is wrong
and any decision it needs; what the repair must not break. A serious or large
one goes there too, as the project writes its other issues.

**In a tracker,** such as GitHub Issues, look only. Create, change or close an
issue where the guidance or the user lets agents do that, not because the
guidance names it; else give the lines at hand-off and ask. Close one only when
its repair has landed.

**Where others can read it,** a public repository's files too, write no security
hole, secret or personal data. Tell the user alone.

**No place named in the guidance?** Write nowhere, also not in a list you find.
Ask once at hand-off where to keep them, with a proposal: the list or tracker
that is there, or `docs/open-issues.md`. Ask too whether you may write the
answer into the guidance as `Open issues`, a no as well, so that nobody asks
again; after a yes, do.

## Offer a clean-up (step 9)

Count the lines that start with `Small issue:` and say at hand-off how many are
open and how old the oldest is. When five are open, or the oldest is two weeks
old, offer once in the conversation to repair in one change those that need no
decision and have no owner, and name what the others wait for. The project can
set other limits, or want no offers; after a no, ask whether to write that down.
Start only when the user or the project allows it. A clean-up is a change like
any other and goes through all steps; it offers no further one.
