# implement-and-verify

[Skill](../../skills/engineering/implement-and-verify/SKILL.md)

## What it does

It gives the agent an order of work for a fix, a feature or a refactor. A small
change goes through the same steps in a line each.

1. **Read the project's guidance** for its commands, rules and owners, and
   say at its first hand-off which of them it leaves out.
2. **Start:** state the outcome and what must stay unchanged, such as loading
   saved data, and check for work that overlaps. Before the full check, bring in
   what others landed meanwhile, where that is allowed.
3. **List what the change touches:** its callers and everything that reads,
   writes or shows the same data or behavior. It also looks for noted small
   issues in those places.
4. **Test first:** a failing test for a bug, the asked-for result for a feature,
   and for every change, tests of what must stay unchanged, where practical.
5. **Change:** fix the cause with the smallest change, reusing what exists.
6. **Check early:** run the fast checks.
7. **Review:** call a new, independent reviewer for every change to code, tests
   or configuration the project does not exempt; a prompt or other text that
   steers a program or an agent counts as code. Review other documents and
   comments itself. Have each repair reviewed too, unless it only adds tests or
   edits documents. After the first review only serious problems start another
   look at once; small ones are repaired together in one closing round. When a
   second repair of the same behavior fails, stop patching, take out what fails
   and let you choose the next approach.
8. **Full check:** run the project's own on the final version. Before landing or
   handing off, run a visible change and look at everything it can alter beside
   the version before it.
9. **Land and hand off:** note what stays open, and land only as the project
   allows, only what belongs to the change and only what passed, or ask you how.
   Say what was not checked and how many small issues are open.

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
| Full check | What must pass before hand-off for each kind of change, how to read its result, and what to look at when the whole result takes long to produce |
| Owners | Who owns which code, schemas, contracts and deployments, so the agent asks before changing them |
| Code limits | The length and complexity your tools enforce |
| Land | How a change gets in, and what only a person may do |
| After landing | Cleaning up and installing |
| Open issues | Where to note a problem that stays open, and where to look for small ones before a change; for a tracker, whether agents may open and close issues there; from how many on to offer a clean-up |

Where one is missing, the agent names it at its first hand-off. Without
**Land**, it leaves the change unlanded and asks how to land it. Without **Open
issues**, it lists them at hand-off, writes nowhere and asks for a place.

## Common questions

**Does it commit, push or file issues?** Only as your project's guidance or you
allow; when neither says, it leaves the change unlanded and asks how to land
it. It lands nothing whose full check failed unless you or the project allow it.
It fixes what its own change breaks, reports older problems at hand-off and
notes them in the file your guidance names. In a tracker, such as GitHub Issues,
it only looks, unless you say under **Open issues** that agents may open and
close issues there. A security hole or personal data goes to you alone where
other people could read it.

**What if another agent works in the same checkout?** Give each agent its own
worktree where your project allows; [`share-work`](share-work.md) has agents do
that and says who takes what. Otherwise say under **Start**, or in your
request, that each agent keeps a diff of only its own edits for its review and
its commit. The skill itself checks local edits for overlap, never discards or
overwrites the other's work, and reviews and commits only what belongs to its
change. Where
both changed the same lines, it cannot part them and asks.

**Does it always run every test?** It runs your full check as your project
defines it for that kind of change. Without a definition, it runs the tests and
linters, and slower tests, such as against a real database, when the change
depends on them.

**Does every change get an independent review?** Every change to code, tests
or configuration does, however small, unless your project's rules exempt it.
A prompt, a skill or other text that steers a program or an agent counts as
code; the agent reviews other documents and comments itself. An agent that
cannot start a reviewer, such as one without subagents, reviews the change
itself by the same brief, says so, and asks you before it lands. Each
change gets a new reviewer with a fixed
[brief](../../skills/engineering/implement-and-verify/reviewer-brief.md): the
request, what must stay unchanged and the test for each point, the rules, the
diff and the affected places, but not the agent's conclusions. A fork of the
agent's own session would carry them, and a reviewer kept from an earlier change
would carry its own verdicts on it.

**What if each fix breaks another case?** A repair of what a review found often
breaks something the first version had right, so each one goes back to the
reviewer, or to a new one, unless it only adds tests or edits documents. When
two repairs of the same behavior have failed, not counting the change itself,
the agent stops patching and takes out what fails, so that what stays is
reviewed and checked. If that was the whole fix, the problem you reported
remains, and the agent says so. It then looks for the cause, lists every case
and lets you choose the next approach rather than redesigning on its own.

**When does a review end?** A careful reviewer can find one more small thing in
every look, and each repair needs another look. So everything the first review
finds in this change and the agent confirms is repaired. After that, only a
serious problem is repaired at once: the change falls short of your request,
works worse than before, loses, exposes or silently changes data, or has a test
that cannot fail. Small ones wait until nothing serious is left. Then one
closing round repairs them together, and the reviewer reads only that. If one of
these repairs breaks something, it is taken out again, with what builds on it.

**What happens to a small problem that stays open?** The agent notes it where
your project keeps its open issues, on a line of a fixed form with the file, an
example and what its repair must keep:

```text
Small issue: src/report.py; since: 2026-03-03; problem: a month without orders prints an empty line; keep: the footer
```

Whoever changes that place next searches for such lines first, repairs what fits
and says what it left. Each hand-off says how many are open. From five on, or
when the oldest is two weeks old, it offers one change that repairs those that
need no decision of yours and that nobody works on. Say under **Open issues** if
you want other limits, no offers, or clean-ups without being asked. When you say
no, it asks whether to write that down, so that the next session does not offer
again.

**What if my project has no place for open issues?** The agent lists them at
hand-off and asks where to keep them, with a proposal: a list that is already
there, or a new `docs/open-issues.md`. Until you answer it writes nowhere, also
not in a list it finds. It also asks whether it may write your answer into your
project's guidance. Without that, a later session has to ask again.

**How does it handle text people write?** No list of exceptions covers every
wording, and the same goes for other input nobody can list. So code that
interprets it acts only on complete forms it lists and gives the rest a safe
outcome, such as leaving them to a person, and the hand-off says so. A refusal,
mixed wording and an unrelated text are tested too. Expect it to miss an
unusual wording rather than misread it; tell it when you want unusual wordings
read too.

**How do I see what a changed rule changes?** When the rule decides over saved
or real inputs, such as orders, notes or files, ask the agent to run the old and
the new code over them and to explain every answer that changed. That can show
cases nobody thought to test, but only among the inputs you have. The skill does
not ask for this by itself.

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

**How does it differ from Superpowers or Matt Pocock's skills?** Those are
collections of many skills with practices of their own, such as planning,
brainstorming and test-driven development. This is one skill that makes the
agent follow your project's process in a fixed order. It has not been tested
beside Superpowers yet, whose process skills start on the same requests.

**Does an update reach a session that is already open?** Not by itself. A
session keeps the text it loaded, also when its conversation is summarized. Once
the plugin is updated, ask the session to start the skill again, and check that
the folder it names has the new version. If it does not, start a new session, or
run `/reload-plugins` first in Claude Code.

**What if it does not start?** Name it in your request, or add the line that
names it to your project's guidance, as in the
[README](../../README.md#tell-it-about-your-project).

**What if it runs a slow check I did not want?** Say under **Full check** what
must pass for each kind of change, and what to look at when the whole result
takes long to produce.

**What if it reviews more than I want?** Say under **Review** which changes
need one, or which do not. The skill reviews every change to code, tests or
configuration your project does not exempt.

**What if it asks too many questions?** Write down what it asked about, often
**Owners** or **Land**, so it can read the answer next time.

**Where do its ideas come from?** Mostly from mistakes seen in real changes. A
few are borrowed: the reported result, tests that cannot fail and checks for
mechanical mistakes from [Matt Pocock's skills](https://github.com/mattpocock/skills),
and a written brief for the reviewer from
[Superpowers](https://github.com/obra/superpowers).

## It's working if

- you see the list of affected places before the first edit;
- a bug fix comes with a test that failed first, with the wrong result you
  reported;
- each new test was seen to fail once, so it can catch a mistake, and the
  reviewer gets a test, or "no test", for each thing that must stay unchanged;
- before it landed or was handed to you, a change you can see was run and looked
  at beside the version before it;
- the hand-off quotes the full check's own result when it ran, and says who
  reviewed the change and what was not checked;
- the first hand-off names the rules your guidance leaves out, and the agent
  asks how to land when nothing says;
- the hand-off says how many small issues are open, and none is only mentioned
  there once your project has a place where the agent may write them;
- after a second repair of the same behavior fails, you get a choice of
  approach, not a third patch, and nothing half-working is left in the change.
