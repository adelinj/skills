# Working rules

Rules to copy into your project's `AGENTS.md` or `CLAUDE.md`, for when agents
work in it for days, several at a time, or Claude Code and Codex together. The
skills work without them. The facts and rules here tell them more about your
project and say how its rules change.

`implement-and-verify` already checks for overlapping work, tests each change,
briefs an independent reviewer, reads the full check's own result, notes what
stays open and cleans up only what is its own. `share-work` already gives each
item one owner and each session its own worktree, and runs heavy work one at a
time. `maintain-docs` covers where decisions belong and how to shorten
documents, and `prepare-proposal` what you need to see before you decide. Don't
repeat those rules here.

Copy only what fits your project and delete the rest. Every session reads this
text, so a rule that does not fit costs something and buys nothing. Keep the
reasons the rules give, so an agent can apply them sensibly. For mistakes that
recur across sessions, see [Shared notes](#shared-notes).

## Project Facts to add

These add to the facts in the
[README](../README.md#tell-it-about-your-project). Replace the parts in angle
brackets.

```markdown
- **Start:** fetch first, so the check for overlapping work sees the latest,
  and include the other worktrees (`git worktree list`). Re-read this file
  before a task if it changed since your session began, since other sessions
  change it. In a new worktree, run `<setup command>` first.
- **Land:** <one of the three below>
- **After landing:** remove your worktree by name with `git worktree remove`
  once its branch has landed and it holds no uncommitted work and no commit
  that has not landed. Check `git status --ignored` in it first, since removing
  it deletes its ignored files too. Delete the branch.
- **Other sessions:** several agents work here at the same time. Stop only
  processes you started, by task or process ID and never by name, which can
  match another agent's.
- **Temporary files:** in the session's scratchpad where there is one,
  otherwise in one `/tmp/<project>-<task>/` folder, never as loose files, so
  they can be found. Remove them at hand-off unless asked to keep them.
  Give each subagent a new folder inside yours and remove what it leaves there,
  since a subagent can stop early.
```

For **Land**, with pull requests:

```markdown
- **Land:** open a pull request; a person merges it.
```

Or straight onto `main`, when no person merges:

```markdown
- **Land:** on `main`, one change at a time: rebase onto `origin/main`, run the
  full check, push, then fast-forward the main checkout (`git pull --ff-only`).
```

Or onto `main` without pushing, where a person pushes:

```markdown
- **Land:** commit on `main`; push only when asked.
```

When several agents or sessions work at the same time, add what the
[`share-work`](engineering/share-work.md) skill reads:

```markdown
Use the `share-work` skill before you take an item, change code or start heavy
work.

- **Work list:** `<docs/roadmap.md>` on `main`. An owner line, its review lines
  and a short item where there is none land there at once and by themselves,
  without the full check. <The session "Coordinator"> frees an item whose
  session is gone.
- **Heavy work:** <the full check, if it takes two minutes or more>, long test
  runs, <app builds, large local models>. Start it with `<command>`, which waits
  for its turn.
- **Agents:** Claude Code and Codex. To ask the other for a review: <how>, with
  the brief and the findings in <a folder that both can write>.
```

Where a person merges every change to `main`, keep the work list where a line
can be added at once: GitHub Issues, or one file outside Git, named by its full
path, that every session can write.

Leave **Heavy work** out where every agent's own guidance for all projects
already lists it and names the command; Claude Code and Codex read different
files. Even then, say here when this project's full check is too short to count
as heavy, or it waits behind jobs of hours. Where there is no waiting
command, give the full check a lock that makes a second one wait, and name the
lock instead.

To see how often each skill leads a change, add this to **Land**:

```markdown
The commit message ends with the trailer `Skill: <name> <version>` for the
skill that led the change, such as `implement-and-verify`, or `Skill: none`.
```

When agents in the same checkout cannot each have a worktree, see
[What if another agent works in the same checkout?](engineering/implement-and-verify.md#common-questions)

### Shared notes

Choose a file every session can see and update at once. A line on an
unmerged branch is invisible to the next session. No skill is needed.

```markdown
- **Shared notes:** `<file>`. When someone reports a mistake in finished work, look there for an earlier one like it and leave one dated line. The second time, propose what would prevent it, and write the proposal there before the yes, which may reach another session: the change, when to undo it and a day to look back. Put that day on `<the work list>`. On that day count how often it could have happened and how often it did, then propose to keep or undo it.
```

First try to make the mistake impossible. Then try a test or check, a tool
that does the step, a clearer brief or rule. Add a new rule last.

Two agents tried this in invented projects over four chains of three separate
sessions. In all four they saved the date and raised it unasked. In two they
also counted unasked.

## Rules to copy

```markdown
## Working together

- Treat the user's ideas and questions as proposals to improve, not to
  confirm. Weigh them against the project's goals and these rules, recommend
  the best version, and say plainly when something is not worth having. Once
  the user decides, follow the decision.
- Assume uncommitted changes you did not make belong to the user or another
  agent, and leave them alone unless the user asks.

## Changing these rules

- When a useful constraint suggests a rule, bring it to the user. For any
  proposed rule, show a concrete example, the wording, what it affects and
  how to check it. Keep working under the agreed rules. Mark the proposal
  pending in <where open issues go>, linking to it if already written down.
  Never silently turn a local choice into a project rule or add a failing
  check for a rule the user has not agreed.
- After agreement, put the rule in one place: this file for what every change
  needs, <a linked guide> for detail. Add a check when the rule can be tested,
  and date it: "(agreed 3 March 2026)".
- Keep this file within 24 KiB, checked by a test. By default Codex reads at
  most 32 KiB of `AGENTS.md` files, all of them together, and drops the rest
  without saying so.
```

## Adding a rule to this page

A rule joins this page when it passes four tests:

- **General:** it holds beyond the project it came from, written without that
  project's product, language, framework or machine.
- **Not covered:** neither a skill, its reviewer brief nor this page says it
  already. Extending a line here beats adding one.
- **Earned:** it came from a mistake seen in real work. The commit that adds it
  here names the mistake, in general terms, and when the rule was agreed.
- **Transfers:** a second project needs it or has adopted it. This
  repository's owner can waive this test for a rule that is plainly general.

A project whose rules feed this page marks such a rule when it agrees it: a
"Shared rule candidate:" line where it keeps open issues, with the rule's
general wording, the date and the mistake behind it, so it can be found later.
That step belongs in the project's own rules rather than in the rules to copy,
since only a project that feeds this page needs it.

The text to copy, every fenced block on this page, stays within 4 KiB, which
`scripts/check.py` checks. Past that, a new rule replaces or merges with one
already here. A rule leaves when the projects using it drop it, or when a skill
comes to cover it.
