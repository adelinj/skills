<img src="skills/engineering/implement-and-verify/assets/icon.png" align="right" width="88" height="88" alt="">

# Code in Check

**Make the change. Run the checks. Know what remains unverified.**

Code in Check gives your coding agent four skills for changing code, sharing
work, keeping documents current and preparing decisions. For a fix, feature or
refactor, the agent follows your project's own commands and rules. Where your
rules say nothing, it asks for a test that can fail and an independent review
([how it works](docs/engineering/implement-and-verify.md#what-it-does)).

For Claude Code, Codex and other agents that read
[Agent Skills](https://agentskills.io).

## Who it's for

People who let a coding agent change code in a repository with tests and
checks, alone or in a team. It helps most where a missed place or a skipped
check is costly: stored data, shared contracts, a fact that several screens
show. It works without written rules, and better with them.

Skip `implement-and-verify` for questions, a review on its own or throwaway
scripts, where its steps cost more than the mistakes they prevent. Each change
takes longer and uses more tokens than without it, mostly for the independent
review of every change to code, tests or configuration.

## Where the skills help

| The agent | The skill |
| --- | --- |
| Fixes one place and misses the others | `implement-and-verify` lists the callers and everything else that reads, writes or shows the same data before the first edit, then tests and reviews against that list |
| Reviews its own work and agrees with it | Gives an independent reviewer the change and the rules, but not its conclusions |
| Keeps patching the same part | Has each repair of the code reviewed, stops when a second one fails, takes out what fails and lets you choose the next approach |
| Writes tests that pass whatever the code does | Takes expected values from the request, and watches each new test fail once |
| Says the checks passed without reading them | Reads the check's own result, and tells you what was not checked |
| Mentions a small problem that is then forgotten | Repairs it before landing or notes it where the project keeps its open issues, and looks there before the next change in that place |
| Fixes a mistake without asking what would catch it | Proposes an automatic check or a change to a reviewer rule for your approval |
| Starts a job another session has taken | `share-work` checks the shared work list and gives each item one owner |
| Shortens a guide and loses an exception | `maintain-docs` asks a second reader to list the original rules and exceptions before reading the shorter version |
| Asks for your yes and leaves out what you would need to give it | `prepare-proposal` shows in one message what the yes covers, the strongest point against it and what it costs |

For repeated mistakes, the [Shared notes rule](docs/working-rules.md#shared-notes) keeps the proposal and review date visible to the next session.

## The skills

- [`implement-and-verify`](skills/engineering/implement-and-verify/SKILL.md):
  carry a fix, feature or refactor from the request to a checked hand-off.
  [Read the guide](docs/engineering/implement-and-verify.md).
- [`share-work`](skills/engineering/share-work/SKILL.md): share one project
  between several agents or sessions: one owner per open item, own worktrees,
  heavy work one at a time, and a switch to the other agent when one is out of
  quota. [Read the guide](docs/engineering/share-work.md).
- [`maintain-docs`](skills/engineering/maintain-docs/SKILL.md): check project
  documents against the code and shorten them, with a second reader who looks
  for lost rules. [Read the guide](docs/engineering/maintain-docs.md).
- [`prepare-proposal`](skills/engineering/prepare-proposal/SKILL.md): prepare a
  design, a feature, a plan or a rule so that you can decide from one message,
  before anything is built.
  [Read the guide](docs/engineering/prepare-proposal.md).

Each works without the others. The guide to `share-work` says
[how to switch it off](docs/engineering/share-work.md#common-questions).

To try them yourself, `evals/` holds
[whole tasks](evals/implement-and-verify/README.md) for `implement-and-verify`
and [short cases](evals/short-cases/README.md) for single rules of all four.

## Install

Pick one way per agent; using two gives you every skill twice. Install it
rather than linking a copy of this repository: an installed skill changes only
when a new version is published, so your sessions never load a half-finished
edit.

**Claude Code**

```bash
claude plugin marketplace add adelinj/skills
claude plugin install adelinj-skills@adelinj
```

**Codex**

```bash
codex plugin marketplace add adelinj/skills
codex plugin add adelinj-skills@adelinj
```

**Any other agent, or files you can edit**

```bash
npx skills@latest add adelinj/skills
```

## Tell it about your project

The skills read your project's own guidance, wherever it is. If your `AGENTS.md`
or `CLAUDE.md` does not say these things yet, a section like this one is the
quickest way, with your own commands. Leave out what does not apply; the agent
names what is missing at the first hand-off of each session. Codex reads
`AGENTS.md` but not `CLAUDE.md`, so with Codex put it in `AGENTS.md`.

```markdown
## Project Facts

Use the `implement-and-verify` skill for a fix, a feature or a refactor.

- **Start:** branch from `main`; run `npm ci` in a fresh checkout
- **Fast checks:** `npm run lint` and the tests beside the changed file
- **Review:** independent for changes to payments or stored data; the agent
  reviews other changes itself
- **Full check:** `npm run verify`; passed when it exits 0; also
  `npm run test:integration` for changes to transactions or events
- **Only documents changed:** `npm run check:docs` instead of the full check
- **Owners:** the payments team reviews `src/billing/`
- **Code limits:** 50 lines per function, complexity 10; ESLint enforces both
- **Documents:** limits in `doc_limits.json`, part of both checks. Review one
  topic a month.
- **Decisions:** `docs/decisions.md`, one entry each with its date and reason
- **Land:** open a pull request; a person merges it
- **After landing:** once it is merged, delete the branch
- **Open issues:** `docs/open-issues.md`
```

With a tracker, say what agents may do there, such as "GitHub Issues; agents may
open and close them". Without that they only look.

The facts are the same in any language; only the commands change. In a Maven
project the checks might read:

```markdown
- **Fast checks:** `./mvnw -q test -Dtest=OrderServiceTest`
- **Full check:** `./mvnw verify -DskipITs`; passed when it exits 0; also
  `./mvnw verify` for changes to persistence or messaging
```

A Gradle project names its tasks the same way, such as `./gradlew test` and
`./gradlew check`.

Then ask for a change as you always do. The agent picks the skill up by itself.

When several agents work in your repository, or one works in it for days,
[Working rules](docs/working-rules.md) has more facts and rules to copy, among
them the three facts `share-work` reads.

## Examples

Requests like these are what it is for:

- *"Fix: an order with a single item ignores its discount code."* It writes a
  test with a one-item order that fails first, fixes the cause, and checks the
  other places that apply discounts.
- *"Add a CSV export to the invoices list."* It tests the export against the
  columns the list shows, and has an independent reviewer check, among the
  rest, that it shows no invoice to someone who should not see it.
- *"Move the tax calculation out of the checkout page into its own module,
  without changing any total."* It makes sure tests cover the totals before
  moving code, and keeps what the calculation accepts and how it fails.
- *"Suggest a rule for tools that come back late."* It tries the rule on last
  month's loans, and shows you which it would have caught, which were doubtful
  and what speaks against it, before it builds anything.

## Results

A controlled comparison with and without `implement-and-verify` is planned,
and its results will be published here either way. The
[`prepare-proposal` guide](docs/engineering/prepare-proposal.md#common-questions)
reports a first trial and what it leaves open.

## License

[MIT](LICENSE)
