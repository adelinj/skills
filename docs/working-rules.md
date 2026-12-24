# Working rules

Rules to copy into your project's `AGENTS.md` or `CLAUDE.md`, for when agents
work in it for days, several at a time, or Claude Code and Codex together. The
`implement-and-verify` skill works without them: it covers how one change is
made, and these cover how agents share a repository and how its rules change.

The skill already checks for overlapping work, writes a failing test first,
briefs an independent reviewer, reads the full check's own result and cleans up
only what is its own. Don't repeat those here.

Copy only what fits your project and delete the rest. Every session reads this
text, so a rule that does not fit costs something and buys nothing. Keep the
reasons the rules give, so an agent can apply them sensibly. Add a rule of your
own when the same mistake happens a second time.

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
  once its branch has landed and it holds no uncommitted work. Check
  `git status --ignored` in it first, since removing it deletes its ignored
  files too. Delete the branch.
- **Open issues:** fix every issue you find or record it in <where>; never only
  mention it, since a mention is lost when the session ends.
- **Other sessions:** several agents work here at the same time. One agent per
  checkout; a second works in its own worktree. Stop only processes you
  started, by task or process ID and never by name, which can match another
  agent's.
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

When a heavy full check slows the machine down with several agents at once,
add this to **Other sessions**, and give the check a lock that makes a second
one wait:

```markdown
Only one full check runs at a time; a second one waits.
```

To see how often the skill is used, add this to **Land**:

```markdown
The commit message ends with the trailer
`Skill: implement-and-verify <version>`, or `Skill: none`.
```

When agents in the same checkout cannot each have a worktree, see
[What if another agent works in the same checkout?](engineering/implement-and-verify.md#common-questions)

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

- When a mistake that could recur, or a useful constraint, suggests a new rule,
  bring it to the user: the concrete example, the proposed wording, what it
  affects and how it could be checked. Meanwhile work under the agreed rules,
  and record the proposal as pending in <where open issues go>. Never silently
  turn a local choice into a project rule, or add a failing check for a rule
  the user has not agreed.
- After agreement, put the rule in one place: this file for what every change
  needs, <a linked guide> for detail. Add a check when the rule can be tested,
  and date it: "(agreed 3 March 2026)".
- Keep this file within 24 KiB, checked by a test. By default Codex reads at
  most 32 KiB of `AGENTS.md` files, all of them together, and drops the rest
  without saying so.

## Documents

- A document states the current contract and each fact has one home that
  others link to. How the contract came about belongs in the commit message; a
  dated reason for a rule stays.
```

## Adding a rule to this page

A rule joins this page when it passes four tests:

- **General:** it holds beyond the project it came from, written without that
  project's product, language, framework or machine.
- **Not covered:** neither the skill, its reviewer brief nor this page says it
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
already here. A rule leaves when the projects using it drop it, or when the
skill comes to cover it.
