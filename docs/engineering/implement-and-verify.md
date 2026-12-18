# implement-and-verify

[Skill](../../skills/engineering/implement-and-verify/SKILL.md)

## What it does

It gives the agent an order of work for a fix, a feature or a refactor: read the
project's guidance, list what the change touches, test first, change, review, run
the full check and hand off. A small change goes through the same steps in a
line each.

The skill holds no commands. It reads them from the project.

## When to reach for it

The agent picks it up by itself when you ask for a change to code or behavior.
You can also name it: `/implement-and-verify` in Claude Code,
`$implement-and-verify` in Codex.

It is not for questions, advice or a review on its own.

## What it reads from your project

The skill reads these from your project's own guidance, wherever it is:
`AGENTS.md`, `CLAUDE.md`, the README, build files and CI. To write down any that
are missing, the [README](../../README.md#tell-it-about-your-project) has a
Project Facts section to copy.

| Fact | What the skill uses it for |
| --- | --- |
| Start | Preparing a fresh checkout, and which branch to work from |
| Fast checks | Finding mistakes early, before the review and the full check |
| Review | Which changes need an independent reviewer |
| Full check | What must pass before hand-off for each kind of change, and how to read its result |
| Owners | Who owns which code, schemas, contracts and deployments, so the agent asks before changing them |
| Code limits | The length and complexity your tools enforce |
| Land | How a change gets in, and what only a person may do |
| After landing | Cleaning up and installing |
| Open issues | Whether and where to record a problem the change did not cause; without this, the agent reports it at hand-off |

Where one is missing, the agent tells you at hand-off what it assumed.

## Common questions

**Does it commit, push or file issues?** Only as your project's guidance or you
allow. It fixes what its own change breaks and reports older problems at
hand-off.

**Does it always run every test?** It runs your full check as your project
defines it for that kind of change. Without a definition, it runs the tests and
linters, and slower tests, such as against a real database, when the change
depends on them.

**Does every change get an independent review?** No. It follows your project's
rule; without one, it asks for a review when a mistake could lose or corrupt
data, weaken access control or break a contract others rely on, such as an API,
an event or a stored format, or when the change alters behavior that several
places show or decide. Otherwise the
agent reads the whole diff itself. The reviewer gets a fixed
[brief](../../skills/engineering/implement-and-verify/reviewer-brief.md): the
request, the rules, the diff and the affected places, but not the agent's
conclusions.

**Why name the skill in a Project Facts section?** Codex lists a skill's
name without its description, so the line tells it when to use the skill.

**Does it turn every fix into new functions?** No. It extracts a distinct
responsibility rather than growing a long function, and a small fix stays where
it belongs.

**Does it set limits on function or class length?** No. Put yours under **Code
limits** and let your linter enforce them. The skill only tells the agent not to
raise a limit to get past it.

**Does it change my project's rules?** Only with your agreement. When a review
confirms a kind of mistake that could happen again, it proposes an automatic
check if the mistake is mechanical, or else a rule for reviewers, extending one
you already have where it fits, and adds it if you say yes. That is how a
project's own rules grow.

**Where do its ideas come from?** Mostly from mistakes seen in real changes. A
few are borrowed: the reported result, tests that cannot fail and checks for
mechanical mistakes from [Matt Pocock's skills](https://github.com/mattpocock/skills),
and a written brief for the reviewer from
[Superpowers](https://github.com/obra/superpowers).

## It's working if

- you see the list of affected places before the first edit;
- a bug fix comes with a test that failed first, with the wrong result you
  reported;
- each new test was seen to fail once, so it can catch a mistake;
- a change you can see was looked at running, before and after;
- the hand-off quotes the full check's own result and says what was not checked.
