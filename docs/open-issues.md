# Open issues

What is wrong, unchecked or undecided in this repository. Take one out in the change that settles it, and any settled one you find left behind. Small ones are `Small issue:` lines, in the form of the `implement-and-verify` skill. This repository is public: no security hole, secret or private detail.

- `AGENTS.md` does not name `share-work` or the facts it reads. Owner lines would
  be public here, so it needs a decision where they go (found 28 December 2026).
- How well `implement-and-verify` works is not measured well enough to publish.
  The Results section of the `README.md` stays as it is until there is more data
  (decided 29 December 2026).

Small issue: skills/engineering/maintain-docs/scripts/doc_limits.py (entry_problems); since: 2026-12-29; problem: the parts of link addresses count as words, so two unrelated entries that consist mostly of links to one site can still count as the same; keep: a new entry never passes for that where version 0.6.1 refused it

Small issue: skills/engineering/maintain-docs/scripts/doc_limits.py (reworded); since: 2026-12-29; problem: an entry over its limit whose nested items are single words counts as a different one after renumbering them or changing how their links are written, and so does one of three words after a spelling correction; keep: `pair_changes` as it is, and nothing passes that version 0.6.1 refused

Small issue: skills/engineering/maintain-docs/scripts/doc_limits.py (check); since: 2026-12-29; problem: the output names no total of all documents, although the review in the skill asks for it before and after, says "0 documents over their limit" right after a refused entry, and writes "1 words" for a limit of one; keep: exit codes and the messages of refusals
