# maintain-docs

[Skill](../../skills/engineering/maintain-docs/SKILL.md)

## What it does

Suppose the loans manual says a reserved book never renews, even for staff.
A shorter guide says staff loans always renew. Which one should you trust?

The agent looks for the decision you agreed to, follows the renewal code and
reads what the tests actually check. A test for a staff loan and a test for a
reserved book can both pass while missing a staff loan on a reserved book.

If the exception stands, the agent keeps it with the renewal rule and links
there from the staff guide. If the code renews the book, it reports the defect.
If it cannot tell what you decided, it shows you the evidence and asks.

## When to reach for it

- “Audit the handbook against the code. Tell me where they disagree.”
- “Shorten the loans manual. Show me what you took out and why.”
- “We made this mistake twice. Do we need a rule?” See [Shared notes](../working-rules.md#shared-notes).
- “Review the part of the handbook that grew most since last month.”

An audit gives you findings. Ask for a cleanup to get edits. Ordinary code
changes need no separate review of the whole collection. If the project has
only a few short pages and you requested no particular edit, the agent says
so and stops. Ask it to shorten even a one-page README and it does.

## Common questions

**What does the second reader see?** First, just the original. The reader
lists its rules and quotes the conditions on each. Only then do they see
the draft and look for anything lost or weakened. Then they go the other way
and check that each new sentence holds for every case it now covers. When two
rules are merged, a condition of one easily spreads to both. The author's
reasons come last. The author repairs what the reader found, and the reader
checks the repairs. Until then the cuts are a proposal.

**How much goes on the list of cuts?** Only changes of meaning, moves and
removals. For example, “Staff guide: repeated rule removed. Renewals in the
loans manual keeps ‘even for staff’.” Leave out sentences that just got
tighter, and keep the list short.

**What if Git has the old page?** A commit message or issue recording an
investigation gives the agent somewhere to point readers. If only an old
copy of this page tells the story, you decide whether to cut it.

**Does a test replace the words?** A test can carry the examples. Keep the
promise readers rely on, its exceptions and any reason needed to apply it.
When a test already prevents a mistake, the agent can point to it and leave
the rules alone.

**How often does it run?** When you ask or a job you set up asks. Set the
interval in [Project Facts](../../README.md#tell-it-about-your-project).
The agent looks for the previous review in commit messages. Compare word
counts across the collection. Moving half a manual into a new file saves
no words.

**Do I need a new check?** Use the project's own checks first. For Markdown
in Git, the optional [word check](../../skills/engineering/maintain-docs/scripts/doc_limits.py)
uses Python 3 and its standard library. Claude and Codex run the same command.
From the project, set `skill` to the folder containing this skill's `SKILL.md`.
To check uncommitted work against the last commit, run both commands.

```sh
python3 "$skill/scripts/doc_limits.py" --base HEAD
python3 "$skill/scripts/doc_limits.py" --base HEAD --removed
```

The first checks the files on disk, including new files Git doesn't ignore, and
counts the words of all `.md` and `.markdown` files together, before and now.
Without `--settings`, limits give advice only. For files on disk the default
comparison is with `HEAD`. Use `--base` with an earlier commit to include
work already committed.

The second lists sentences that disappeared. It can flag a rewording yet
miss a rule moved into old meeting minutes. Read the diff alongside it.
Both commands return a nonzero exit code on errors. Exit 1 means a failed
rule or invalid setting, and 2 means the comparison could not run.

**How do we set our own limits?** The [defaults](../../skills/engineering/maintain-docs/scripts/doc_limits.json)
suggest 2,000 words per file. A longer file may stay as long or shrink. The
check cannot tell moved text from new text: without settings of yours it says
when all documents together did not grow, and you judge whether to cut.
The check counts words separated by whitespace, including Markdown marks and
code. With `--settings`, each new file needs its own limit or a reason to
exempt it.

Adapt the [example](../../skills/engineering/maintain-docs/scripts/doc_limits.example.json)
to paths that exist in your project. Keep the settings in Git so the check
can compare them with the old ones. For example, with `doc_limits.json` in
the project root, check the branch and your working files together.

```sh
python3 "$skill/scripts/doc_limits.py" --settings doc_limits.json
```

To make this part of your project's own check, copy `doc_limits.py` into the
project, such as to `tools/`, and run the copy, always with `--settings`. The
folder of an installed skill changes with each version, and other computers may
not have it. Take over later versions yourself.

```sh
python3 tools/doc_limits.py --settings doc_limits.json
python3 tools/doc_limits.py --settings doc_limits.json --removed
```

- `main` names the branch to find the common ancestor with. To compare
  two commits, give both `--base REV` and `--head REV`.
- `documents` overrides `default` for named files. In the example, `only_warn`
  lets the requests list grow. The `entries` limit applies to items starting
  in the first column. It counts the marker, nested items and indented
  paragraphs, even after a blank line. An entry that was longer before may stay
  as long, also moved or reworded; a different text in its place has to fit.
  The check compares words, so a complete rewrite counts as a different text.
  It counts all entries over the limit, also those that may stay, and names the
  lines of the first ten.
- `together` holds the whole handbook to its previous size. Only an increase
  in `granted` gives the group extra words, once. Review changes to the paths
  too. A file moved outside the group can disappear from its total.
- `free` exempts the minutes from file limits. Group limits still count every
  matching file. In `free` and `together`, use a trailing slash for a folder.

## It's working if

- A new reader can find the renewal rule and answer the staff case correctly.
- You can see what got shorter, where each exception survived and which
  disagreements still need a decision.
- A regular review leaves fewer words across the collection or a clear reason
  why the next cut would cost a reader something.
