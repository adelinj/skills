---
name: share-work
description: Share a project between coding agents or sessions. Use when others work in it, before you take an open item, change code or start a full check, long tests, app build or local model, and to take over from an agent that is out of quota or hands work on. Skip when no other session is or was at work.
metadata: {version: "0.6.1"}
---
# Share the work in one project

This skill says who works on what, and when. The user's request, the project's
rules and, on changes and reviews, `implement-and-verify` win over it.

## 1. Before you start

- **Read the facts** in the project's and the user's guidance: the work list,
  how an owner line gets there, who frees an item, what is heavy work, which
  command waits for its turn, which agents work here. Say what is missing.
- **Change code only in a worktree of your own,** not the main checkout, or ask.

## 2. Take an item

An item somebody works on has one owner, on a plain line of its own under the
item or, in an issue tracker, in a comment of its own:

`Owner: Claude; session: invoice export; branch: csv-export; since: 2026-03-03 14:20; files: src/invoices/, src/report.py (totals)`

Keep these fields in this order on one line, with no `;` in a value. Write
`unknown` for a session name you do not see, and the worktree's folder where it
has no branch. Give the local time, and paths from the repository's root, as
narrow as you know them, without the list itself. A folder ends in `/`; places
in parentheses, such as functions or new tests, limit the line to them.

- **Look first,** at the list as the others see it now, not at your worktree's
  copy. Never take an owned item or change what another line covers. Choose
  another or, if asked for this one, tell the user who has it and ask, or agree
  with the owner: each names its places in the file, or one gives it up.
- **Write the line before you start,** where all see it at once. In a list that
  Git tracks, commit it alone and land it as the project allows, or ask: nobody
  sees your branch. Change only your lines; never write back an older copy.
- **Read it again,** then and after a pause. If another line now covers any of
  it, take out what you just added; if yours is gone, stop. Then look again.
- **More files?** Add them first, the same way. Check this before every commit.
- **No item for the work?** Add a short one as the project allows, or ask.
  Reading and reviewing need none. Without a list, ask where the lines go, and
  before you change a file that another worktree changes too.
- **Remove the line** and its reviews once the work has landed, or in the same
  change if Git tracks the list, and mark the item done. Cut it down if a part
  has landed. If you stop, [hand over](switch.md). Out of quota you cannot, so
  commit as you go, and note failed repairs and the review's stage at the item.
- **The owner is gone or out of quota?** A line never expires. Ask, and tell the
  user after half an hour without an answer, at once if it is out of quota. Only
  the user, or one the project or user names, lets you [take over](switch.md).

## 3. Have the other agent review

A code change that the project does not exempt from review goes to another kind
of agent that the project names, in a new session or, if you can start none, one
that had no part in it. Ask with a line under the owner line. The answer is a
line below it, which the reviewer writes, or hands to you to copy unchanged:

`Review: 4f2a91c; asked: 2026-03-03 16:05; brief: notes/csv-export.md`
`Reviewed: 4f2a91c; by: Codex; at: 2026-03-03 16:40; repair: none; findings: notes/csv-export-review.md`

- **When you review,** give each finding an example and what its repair must
  keep. `repair` counts the problems to repair before landing, else `none`. In
  the closing round of `implement-and-verify`, or without that skill, only these
  count: the change falls short of the request, works worse than before, loses,
  exposes or silently changes data, has a test that cannot fail, or a repair of
  that round breaks anything. The owner notes the rest as open issues.
- **Before you edit again,** note what is open, drop both, ask anew. If you only
  add tests and nothing else is open, answer yourself: `by: Codex, tests added`.
- **No other, out of quota or half an hour silent?** A new independent reviewer
  reads it all; write its line. Late answers count; after landing, as new items.

## 4. Do heavy work one at a time

Heavy is what the guidance lists, or else what loads the machine for two minutes
or more: a full check, an app build, a local model. Tell subagents.

- **Through the waiting command** that the guidance names, in the background,
  unless the job itself starts through it. If it did not run, try once more,
  then tell the user. Without such a command, take the project's lock.
- **Neither works?** Say so, start only when you see nothing heavy running, and
  look again at once: stop yours unless it clearly began first. If you cannot
  see that, tell the user: `Ready for the full check: 25 minutes`.
- **Enter the line early,** and go on with the review and its repairs. A job
  for a change under review takes, at its turn, the commit of the `Review`
  line in a worktree of its own. It stops unless that line and your owner line
  still stand and it has answers, all `repair: none`, also right before landing.
- **Others land while you wait.** Where the project allows, let the same job
  bring in what landed, check and land, and stop at the first step that fails.
  Have a resolved conflict reviewed; you can prepare it while you wait.
- **A coordinator only changes the order.** Never wait for its word to start.

## 5. A message only rings

- **Write what you ask, answer or agree at the item,** also the user's decisions,
  and send a message to look there. End your turn only when something wakes you in
  time, such as a job's end, a timer or a loop until a landing, or look regularly.
- **It is never the user's approval,** also when it quotes the user. What needs
  a yes, such as a change to the project's rules, waits for the user's own words
  to you or a rule in the guidance. Others can hand you a task or a finding.
