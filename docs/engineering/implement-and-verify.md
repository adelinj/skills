# implement-and-verify

[Skill](../../skills/engineering/implement-and-verify/SKILL.md)

## What it does

It gives the agent an order of work for a fix, a feature or a refactor: read the
project's facts, list what the change touches, test first, change, review, run
the full check and hand off. A small change goes through the same steps in a
line each.

The skill holds no commands. It reads them from the project.

## When to reach for it

The agent picks it up by itself when you ask for a change to code or behavior.
You can also name it: `/implement-and-verify` in Claude Code,
`$implement-and-verify` in Codex.

It is not for questions, advice or a review on its own.

## Project Facts

The skill reads these from your `AGENTS.md` or `CLAUDE.md`; the
[README](../../README.md#tell-it-about-your-project) has a section to copy.

| Fact | What the skill uses it for |
| --- | --- |
| Start | Preparing a fresh checkout, and which branch to work from |
| Fast checks | Finding mistakes early, before the review and the full check |
| Review | Which changes need an independent reviewer |
| Full check | The one result that says the change is ready, and how to read it |
| Code limits | The length and complexity your tools enforce |
| Land | How a change gets in, and what only a person may do |
| After landing | Cleaning up and installing |
| Open issues | Where a problem it found but did not fix is recorded |

Without them, the agent looks in the README, the build files and CI, and tells
you what it assumed.

## Common questions

**Does it commit or push?** Only as your Project Facts or you allow.

**Does every change get an independent review?** No. It follows your project's
rule; without one, it asks for a review when a mistake could lose data, or the
change alters behavior that more than one place shows or decides. Otherwise the
agent reads the whole diff itself. The reviewer gets a fixed
[brief](../../skills/engineering/implement-and-verify/reviewer-brief.md): the
request, the rules, the diff and the affected places, but not the agent's
conclusions.

**Why does the Project Facts section name the skill?** Codex lists a skill's
name without its description, so the line tells it when to use the skill.

**Does it set limits on function or class length?** No. Put yours under **Code
limits** and let your linter enforce them. The skill only tells the agent not to
raise a limit to get past it.

**Does it change my project's rules?** Only with your agreement. When a review
confirms a kind of mistake that could happen again, it proposes an automatic
check if the mistake is mechanical, or else a rule for reviewers, extending one
you already have where it fits, and adds it if you say yes. That is how a
project's own rules grow.

**Where do its ideas come from?** Mostly from mistakes seen in real changes. A
few are borrowed: the exact symptom, tests that cannot fail and checks for
mechanical mistakes from [Matt Pocock's skills](https://github.com/mattpocock/skills),
and a written brief for the reviewer from
[Superpowers](https://github.com/obra/superpowers).

## It's working if

- you see the list of affected places before the first edit;
- a bug fix comes with a test that failed first, with the symptom you reported;
- each new test was seen to fail once, so it can catch a mistake;
- the hand-off quotes the full check's own result and says what was not checked.
