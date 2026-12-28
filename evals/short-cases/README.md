# Short cases

Each case in `cases.json` puts one situation and the skills' text to a fresh
agent and compares what it would do with the expected answer. They cover rules
that are hard to bring about in a whole task: the closing round of a review,
small issues that stay open, what a `Reviewed` line says, and a switch from one
agent to another. They ask what an agent would do; whether it does so in real
work, [the evals of `implement-and-verify`](../implement-and-verify/README.md)
and trials have to show.

```bash
python3 ask.py --answers 2
```

```bash
python3 ask.py --agent codex first-look second-look
```

Without names it asks every case. A case with `only` gets the text of that one
skill. Write the expected answer from what the owner agreed, before you change
the skill, and see the case fail on the old text where the rule is new.
