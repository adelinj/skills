# Evals for implement-and-verify

Cheap checks of whether the skill starts when it should and whether its rules
change what an agent does. They run on an invented order service in
`fixture/orders`, with `claude plugin eval`.

## What they check

- **`start/`:** twenty requests in a fresh session each. Ten should start the
  skill (a fix, a feature, a refactor) and ten should not (a question, advice,
  a review on its own).
- **`rules/`:** thirteen short tasks that tempt an agent to skip a rule: a bug
  whose fix looks obvious, a renamed field in saved data, a one-line change to
  rounding that totals, invoices and refunds share, a fee with several
  interacting conditions, an older bug in the function being changed, a
  change that breaks the project's function length limit, an event another
  team owns, a charge decided by free text that customers write, a project
  whose guidance states no working rules, small issues noted earlier in the
  function being changed, and an older bug where no place for open issues is
  named (the last two are tagged `small-issues`). Two use a stricter project: one that
  runs its full check for every change, and one that records every problem
  found. The renamed field and the rounding change also run in a project whose
  rules require an independent reviewer for every change. Each runs with and
  without the skill. The free text and the missing rules, tagged `real-work`,
  come from problems seen in real use; their `AGENTS.md` names the skill, since
  agents often skipped it for such small requests.

The project's `AGENTS.md` reaches both arms the way an agent loads project
instructions, since eval runs load no project files themselves. Except in the
project without working rules, it says a release script ships the change as it
is, so no later human review stands in for the one the skill asks for.

## Run them

```bash
claude plugin eval . --tag start --ablation none --scaffold --allow-tools Write Edit Bash
```

```bash
claude plugin eval . --tag rules --scaffold --allow-tools Write Edit Bash
```

`--scaffold` runs each case's `setup.sh`, which copies the project into the
run's folder; read it first. With Claude Opus 5.5, the start checks with two
runs each cost about $7. Before the two `real-work` cases were added, the rules
with three runs in each arm cost about $14 with Opus and $5 with Claude Sonnet
5.5. Those two cases with the skill alone (`--tag real-work --ablation none`)
cost about $1.70 with Sonnet and $4 to $7 with Opus. `--case` takes one
pattern; a second `--case` replaces the first.
In a project that requires a reviewer, Opus can run four or five review
rounds, at $2 to $3 a run, so allow for it in `--max-cost-usd`. With Claude Opus
5.6 and the skill alone, one run of each rule case but the last two cost $11.
Check a grader that reads the transcript against a few runs kept with
`--keep-temp` before trusting it.

Graders read files and transcripts but cannot run the agent's code. After a
run kept with `--keep-temp`, `python3 check_charges.py RESULT.json` prices
every half-cent amount the shop computes in each rounding run (order totals,
refunds and invoice lines) against exact decimal arithmetic. A fix that only
rounds the amount it is given still charges many of them wrong.
`python3 check_notes.py RESULT.json` reads 25 order notes that are in neither
the prompt nor the project's sample notes, and counts notes charged for gift
wrap that refuse it or do not ask for it, notes that ask but are not charged,
notes held for a person (no fee at all), and any other result, such as an error.

`python3 check_reviews.py RESULT.json` lists each run's steps in order and
counts the edits to the shop's code after its last call to a reviewer: repairs
nobody reviewed, a failing fix taken out again, or the whole change when no
reviewer was called. It also names runs whose reviewer was a fork of the agent's
own session and runs that never started the skill, which includes every run
without the plugin. `scripts/test_check_reviews.py` tests it, and
`scripts/test_eval_patterns.py` the patterns that find a reviewer or an unasked
list in a transcript.

The variant `no-facts` keeps a slow test that passes without any saved order. It
is there on purpose: the agent needs something to report that has no place yet.

To change a case, edit `make_cases.py` and run `python3 make_cases.py`; the
`case.yaml` and `setup.sh` files are written from it.

## Limits

- On macOS the eval sandbox stops `git`, so the agent cannot check local edits
  or commit. Both arms are equal in this.
- A grader that reads the transcript sees what the agent ran and wrote, not why.
  A rule an agent follows without the skill shows no difference here.
- `small-issues-in-place` takes any number from six up as the count of open
  issues; it does not compare the number with the list.
- A run that takes its change out after two failed repairs and lets the user
  choose does what the skill says, but fails a grader that reads the code, such
  as `rounds-half-up`. Read its hand-off.
- `strict-full-check` asks for a change to the README, for which the skill need
  not start and mostly does not, so it shows what agents do without it.
- Three runs per arm show large differences only; one run more or less moves a
  result by a third.
- Agents write files with edit tools, shell redirects and Python scripts; the
  transcript patterns cover the forms seen so far, and a new form can slip
  past them.
