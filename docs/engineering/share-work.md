# share-work

[Skill](../../skills/engineering/share-work/SKILL.md)

## What it does

It keeps several agents and sessions in one project out of each other's way,
whether they are Claude Code, Codex or others.

1. **Read the project's facts:** where the work list is, who frees an item, what
   counts as heavy work, which command waits for its turn, and which agents work
   there.
2. **Take an item:** write one owner line at it before starting, where every
   session sees it, and remove the line when the work lands. Nobody takes an
   item that has an owner, or changes a file another line covers.
3. **Work in its own worktree,** so no session's edits mix with another's.
4. **Have the other agent review,** or an independent reviewer when it has not
   answered within half an hour.
5. **Do heavy work one at a time,** through a command that waits for its turn,
   or under your project's lock where there is none.
6. **Take no message as your approval,** and change no rule on another agent's
   word.

It decides only who works on what, and when. How a change is made stays with
your project's rules and with [`implement-and-verify`](implement-and-verify.md).

## When to reach for it

The agent picks it up when it knows that others work in the same project. It
often cannot see that by itself, so let your project's guidance name the skill.
You can also name it yourself: `/share-work` in Claude Code, `$share-work` in
Codex.

It is not for a single session at a time, or for splitting one task among an
agent's own subagents.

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
  Owner: Claude; session: invoice export; since: 2026-03-03 14:20; files: src/invoices/, tests/test_export.py
- Show the delivery date in the order list
```

Its form is fixed, so a script or a dashboard can show who works on what, and
flag two lines that cover the same file. In an issue tracker each line is a
comment of its own: two agents that edit one description can erase each other's
line without noticing.

**Why must the line land before the work?** Each session has its own copy of the
files. A line on its own branch stays invisible to the others until the whole
change lands, which is too late. So your project has to let that one line onto
the shared branch at once, or keep the list outside the branches.

**What if I ask for something another session has?** The agent agrees with that
session who goes first, or tells you who has it and asks. It does the same when
it finds halfway that it needs a file another line covers.

**What if a session is gone and its line stays?** Nobody takes the item by
themselves, since a quiet session may only be waiting for you. The agent that
finds the line asks the session and tells you what its branch and worktree still
hold. You free the item, or whoever your project names for it. The next owner
goes on from a copy of the work that is there.

**What if my project has no list?** The agent asks you where owner lines should
go. Until you say, it compares its files with the changes in the other worktrees
and asks before it touches the same ones.

**What if I use only one agent?** Then an independent reviewer reviews, as
without this skill. The rest helps as soon as two sessions run at once.

**What is a waiting command?** A script of yours that takes a heavy job, waits
until no other one runs, runs it and passes on its exit code, or says that it
did not run. The skill does not bring one. One for the whole machine is better
than a lock in each project, which does not see the other projects' jobs.

**Can a session hand out the turns instead?** Better not. A message reaches some
agents only when their turn has ended, which can be too late, while a command
that waits starts the job by itself. A coordinating session can still change the
order.

**What if there is no waiting command?** The agent uses your project's lock.
Without one it looks at what is running and starts only when nothing heavy is.
Two sessions that look at the same moment can still start together.

**Can one agent tell another that I said yes?** No. A message can bring a task or
a finding and, where your project or you say so, a freed item. What needs your
yes needs it from you in that session, or as a rule in your project's guidance.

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
- no two lines cover the same file;
- each session that changes code shows its own worktree in `git worktree list`;
- the hand-off says whether the other agent or an independent reviewer reviewed;
- two heavy runs never overlap where they all start through one waiting command,
  or in one project under its lock;
- an agent asks you for a yes even when another agent says you gave it.
