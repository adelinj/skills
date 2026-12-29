# share-work

[Skill](../../skills/engineering/share-work/SKILL.md)

## What it does

It keeps several agents and sessions in one project out of each other's way,
whether they are Claude Code, Codex or others.

1. **Read the project's facts:** where the work list is, who frees an item, what
   counts as heavy work, which command waits for its turn, and which agents work
   there. Then work in its own worktree, so no session's edits mix with
   another's.
2. **Take an item:** write one owner line at it before starting, where every
   session sees it, and remove the line when the work lands. Nobody takes an
   item that has an owner, or changes what another line covers.
3. **Have the other agent review,** or an independent reviewer when it has not
   answered within half an hour or is out of quota.
4. **Do heavy work one at a time,** through a command that waits for its turn,
   or under your project's lock where there is none.
5. **Keep questions and answers at the item.** A message only says to look
   there. It is never your approval, and changes no rule.

It decides only who works on what, and when. How a change is made stays with
your project's rules and with [`implement-and-verify`](implement-and-verify.md).

## When to reach for it

The agent picks it up when it knows that others work in the same project. It
often cannot see that by itself, so let your project's guidance name the skill.
You can also name it yourself: `/share-work` in Claude Code, `$share-work` in
Codex.

It is not for a single session that takes nothing over from another, or for
splitting one task among an agent's own subagents.

## What it reads from your project

Three facts: **Work list**, **Heavy work** and **Agents**. Heavy work can stand
in your guidance for all projects instead, since they share the machine.
[Working rules](../working-rules.md#project-facts-to-add) has them to copy. The
method stands only in the skill, so it is corrected once and every project gets
the correction with the plugin's next update. Your project holds only its facts,
and the list says who has what now.

## Common questions

**What does an owner line look like?** Here one agent has an item and another
item is free:

```markdown
- Export invoices as CSV
  Owner: Claude; session: invoice export; branch: csv-export; since: 2026-03-03 14:20; files: src/invoices/, src/report.py (totals)
  Review: 4f2a91c; asked: 2026-03-03 16:05; brief: notes/csv-export.md
  Reviewed: 4f2a91c; by: Codex; at: 2026-03-03 16:40; repair: none; findings: notes/csv-export-review.md
- Show the delivery date in the order list
```

The form is fixed, so a script or a dashboard can show who works on what, and
flag two lines that cover the same place. The line names the branch because one
session can work on several, and the work of a session that is gone is found
there. The two lines below it say which commit the other agent has read and how
many problems it found that must be repaired before that lands. Where the owner
only added tests after that, it writes the answer for the new commit itself and
says so: `by: Codex, tests added`. A job may read the lines too, so agents add
no field of their own. All three go when the work has landed; a line that stays
holds the next one up.

**Where should the list be?** Where one line shows to every session at once. In
a list that Git tracks, each session has its own copy, so a line stays invisible
to the others until it lands; your project then has to let that one line onto
the shared branch before the work. It also stops a job that wants to land when
somebody's line came in during its check. A list outside Git has neither
problem: one file that all sessions can write, or an issue tracker, where each
line is a comment of its own.

**What if two sessions take the same item at the same moment?** Each reads the
list again after writing. The one that finds another line for the same item or
file takes its own out and looks again, so two never start on one item. This
holds only while each session changes its own line and never writes back an
older copy of the whole list.

**What if I ask for something another session has?** The agent agrees with that
session who goes first, or tells you who has it and asks. It does the same when
it finds halfway that it needs a file another line covers.

**Can two sessions change the same file?** Yes, when they agree on different
places in it. Each then names its own in brackets, such as `src/report.py
(totals)`. Whoever lands second brings in the first one's change before the
check.

**What if a session is gone and its line stays?** Nobody takes the item by
themselves, since a quiet session may only be waiting for you. The agent that
finds the line asks the session and tells you what its branch and worktree still
hold. You free the item, or whoever your project names for it. The next owner
goes on from a copy of the work that is there.

**What if an agent runs out of quota?** If it was to review, nobody waits the
half hour: a new independent reviewer, of whatever kind still has quota, starts
at once. If it was doing the work, the other one tells you what is there and, if
known, when the quota returns. You say which items it takes over and which wait.
A job that was already waiting for its turn still checks and lands what was
reviewed, unless somebody else has taken the item over.

**Can I switch from one agent to the other?** Yes, in both directions, also
when no quota is short: "Codex, take over the CSV export from Claude." The new
owner puts its own line in place of the other's and goes on in its own worktree
from a copy of the branch, with the edits that were not committed yet. The first
one's worktree stays as it was. If the first one is still at work, it stops its
jobs and writes down where things stand first. When it comes back, it sees that
its line is gone and changes nothing for that item. As one of the authors it
does not review it either, but a new session can. Two things do not move along:
a yes you gave the first agent, and what you said only in its conversation. So
agents note at the item what you decide, and the new one asks again before it
lands, unless your project's rules allow it. The steps are in
[Switch to another agent](../../skills/engineering/share-work/switch.md).

**What if my project has no list?** The agent asks you where owner lines should
go. Until you say, it compares its files with the changes in the other worktrees
and asks before it touches the same ones.

**What if I use only one agent?** Then a new independent reviewer of the same
kind reviews at once, as without this skill. The rest helps as soon as two
sessions run at the same time.

**Does it bring another agent into my project?** No. A review goes to another
kind of agent only where your project's **Agents** fact names one, for every
change or only for some, such as those to saved data. So name there only those
that should work in it. To keep one out of a single task, say so in your
request, which wins over the skill.

**Can I switch it off and keep `implement-and-verify`?** Yes, neither needs the
other. For one task, say so in your request. For one project, write in its
guidance that agents do not use `share-work` there. To block it in the settings:

- **Claude Code:** add this to `~/.claude/settings.json`, or to
  `.claude/settings.json` in one project. Claude still lists the skill but can
  no longer start it; you can, by its name.

  ```json
  {"permissions": {"deny": ["Skill(adelinj-skills:share-work)"]}}
  ```

- **Codex:** add this to `~/.codex/config.toml`. It takes the skill off the list
  in every project; in a project's own `.codex/config.toml` it had no effect
  when tried with version 0.179.

  ```toml
  [[skills.config]]
  name = "adelinj-skills:share-work"
  enabled = false
  ```

Rules on sharing work that stand in your own guidance stay in force.

**When does a review end?** With
[`implement-and-verify`](implement-and-verify.md#common-questions), as it says:
small problems are repaired once more together, in a closing round, and after
that only a serious one holds up the landing. Without that skill only serious
ones ever do. The number in the `Reviewed` line says how many must be repaired
before the landing. What stays open goes where your project keeps its open
issues.

**What is a waiting command?** A script of yours that takes a heavy job, waits
until no other one runs, runs it and passes on its exit code, or says that it
did not run. The skill does not bring one. One for the whole machine is better
than a lock in each project, which does not see the other projects' jobs.

**Can a session hand out the turns instead?** Better not. A message can lie
unread until a busy agent's turn ends, perhaps hours later, while a command that
waits starts the job by itself. A coordinating session can still change the
order. For the same reason agents write their questions and answers at the item,
where the other one looks anyway.

**What happens while a check waits?** The review and its repairs go on. The
agent enters the line early, and when the turn comes the job takes the commit
that was sent to the review last, if nobody who read it found something to
repair. It looks at the answers once more before it lands. So nobody loses a
place over a repair, and nothing lands that nobody read. Other work can land
meanwhile, and a check of the version before it proves little. Where your
project allows it, one job therefore brings in what landed, checks and lands,
and stops at the first step that fails. The next job in the line then starts
from what it landed. A heavy job that belongs to no change under review, such as
a model run, only waits for its turn.

**What if there is no waiting command?** The agent uses your project's lock.
Without one, or when a named command cannot start there, it starts only when it
sees nothing heavy running, and looks again at once: of two that began together,
only the first goes on. For these seconds both run, which only a waiting command
or a lock prevents. Where the agent cannot see what runs, as in some sandboxes,
it tells you, with a line such as `Ready for the full check: 25 minutes`.

**Can one agent tell another that I said yes?** No. A message can bring a task
or a finding and, where your project or you say so, a freed item. What needs
your yes needs it from you in that session, or as a rule in your project's
guidance.

**What if my agent waits for a change that another session lands?** Nobody tells
it. It starts a loop in the background that looks every minute or so at the
branch where your project lands changes, after a fetch if that is on a server.
The loop ends once the change is there, which wakes the agent, and also after a
set time, since a landing can fail or be given up. Let it look for the change
itself, such as a new sentence in the file: another commit there can be somebody
else's, and a commit's ID changes when it is squashed or rebased. An agent that
nothing can wake stays at work and looks again now and then.

**Does a small fix need an owner line too?** Yes, if it changes files and other
sessions are at work. It costs one line, and nobody can tell beforehand which
small fix touches a file somebody else is changing.

**What if a rule does not fit?** If that is so only in your project, write what
differs in its guidance, which wins over the skill. If it is so everywhere,
propose the correction to
[this repository](https://github.com/adelinj/skills/issues) rather than keep a
second version of the method in your project.

## It's working if

- every item in work has one owner line, on the shared list, from before its
  first edit;
- no two lines cover the same place, and none stays after its work has landed;
- each session that changes code shows its own worktree in `git worktree list`;
- the hand-off says whether the other agent or an independent reviewer reviewed;
- two heavy runs never overlap where they all start through one waiting command,
  or in one project under its lock;
- an agent asks you for a yes even when another agent says you gave it.
