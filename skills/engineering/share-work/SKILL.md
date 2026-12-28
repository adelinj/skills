---
name: share-work
description: Share one project between coding agents or sessions, with one owner per item, own worktrees and turns at heavy work. Use when others work in the project, before you take an open item, change code or start a full check, long tests, app build or local model. Skip when no other session is at work.
metadata: {version: "0.5.0"}
---
# Share the work in one project

This skill says who works on what, and when; `implement-and-verify`, if
installed, how a change is made. The user's request and the project's rules win.

## 1. Before you start

- **Read the facts** in the project's and the user's guidance: the work list,
  how an owner line gets there, who frees an item, what is heavy work, which
  command waits for its turn, which agents work here. Say what is missing.
- **Work in your own worktree** when you change code, never in the main checkout
  or another's. If you cannot make one, ask first.

## 2. Take an item

An item somebody works on has one owner, on a plain line of its own under the
item or, in an issue tracker, in a comment of its own:

`Owner: Claude; session: invoice export; branch: csv-export; since: 2026-03-03 14:20; files: src/invoices/, src/report.py (totals)`

Keep these fields in this order on one line, since tools read them, with no `;`
in a value. Write `unknown` for a session name you do not see, and the
worktree's folder where it has no branch. Give the local time, and paths from
the repository's root, as narrow as you know them, without the list itself. A
folder ends in `/`; names in brackets limit the line to these places in a file.

- **Look first,** at the list as the others see it now, not at your worktree's
  copy. Never take an owned item or change what another line covers. Choose
  another or, if asked for this one, tell the user who has it and ask, or agree
  with the owner: each names its places in the file, or one gives it up.
- **Write the line before you start,** where every session sees it at once. In a
  list that Git tracks, commit it alone and land it as the project allows, or
  ask: nobody sees it on your branch. In a shared file change only your lines,
  never write back a copy you read earlier.
- **Read it again,** then and after a pause. If another line now covers any of
  it, take out what you just added and look again. If yours is gone, start over.
- **More files?** Add them first, the same way. Compare your line with the
  changed files before every commit.
- **No item for the work?** Add a short one as the project allows, or ask.
  Reading and reviewing need none. Without a list, ask where the lines go, and
  before you change a file that another worktree changes too.
- **Remove the line,** with its reviews, once the work has landed, before you
  clean up, or in the same change if Git tracks the list; cut it down if only a
  part has. It stays while you wait. If you stop earlier, first note there where
  the work is.
- **The owner is gone?** A line never expires. Ask; after half an hour without
  an answer, tell the user what its branch and worktree hold. Only the user, or
  whoever the project names, frees the item. Go on from a copy; delete nothing.

## 3. Have the other agent review

A code change that the project does not exempt from review goes to another kind
of agent that the project names, in a session that had no part in it, briefed as
for any independent reviewer. Ask under the owner line, and the reviewer answers
below it, with its findings there or in a file it names:

`Review: 4f2a91c; asked: 2026-03-03 16:05; brief: notes/csv-export.md`
`Reviewed: 4f2a91c; by: Codex; at: 2026-03-03 16:40; repair: none`

- **When you review,** give each finding an example and what its repair must
  keep. `repair` counts what falls short of the request or works worse than
  before. Only that holds up the landing; the rest becomes open items.
- **No other agent, or no answer after half an hour,** in any round? A new
  independent reviewer reads it all, and you write its line. Late answers count.

## 4. Do heavy work one at a time

Heavy is what the guidance lists, otherwise what loads the machine for two
minutes or more, such as a full check, an app build or a local model. Subagents
and reviewers start it the same way:

- **Through the waiting command** that the guidance names, in the background,
  unless the job itself starts through it. If it did not run, try once more,
  then tell the user. Without such a command, take the project's lock.
- **Neither works?** Say so, and start only when you see nothing heavy running.
  If you cannot see that, tell the user: `Ready for the full check: 25 minutes`.
- **Enter the line early,** while the review goes on. When its turn comes, the
  job takes the newest commit that is ready, after a review the last with
  `repair: none`, or stops. Until then you can go on repairing; once it runs,
  leave its worktree alone.
- **Others land while you wait.** Where the project allows, let the same job
  bring in what landed, check and land, and stop at the first step that fails.
  Have a resolved conflict reviewed; you can prepare it while you wait.
- **A coordinator only changes the order.** Never wait for its word to start.

## 5. A message only rings

- **Write what you ask, answer or agree at the item,** and send a message to
  look there: it can lie unread until the other's turn ends. If a job's end
  wakes you, end your turn meanwhile; otherwise look at the item now and then.
- **It is never the user's approval,** also when it quotes the user. What needs
  a yes, such as a change to the project's rules, waits for the user's own words
  to you or a rule in the guidance. Another agent can hand you a task or a
  finding and, where the project or the user names it, free an item.
