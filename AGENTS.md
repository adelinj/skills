# AGENTS.md

Public skills for coding agents. Keep every file free of private projects,
people, companies and paths, and use invented examples.

## Project Facts

Use the `implement-and-verify` skill for a fix, a feature or a refactor.

- **Full check:** `python3 scripts/check.py`,
  `python3 -m unittest discover -s scripts` and
  `claude plugin validate . --strict`; all exit 0
- **First use:** before a version after 0.6.1 is pushed, let a fresh session use
  it for a real task in a project where it was not written. Its brief names the
  `SKILL.md` files of this checkout, to follow instead of the installed ones. Ask
  what got in its way or was left to guess, and repair that or put it into the open
  issues: a review of the text alone does not find it
- **Land:** commit on `main`; push only when the owner asks
- **After landing:** once pushed, update the installed plugin
  (`claude plugin update adelinj-skills@adelinj`; for Codex,
  `codex plugin marketplace upgrade`). `scripts/link-skills.sh` links this
  checkout instead, only to try a change before it is pushed; remove the links
  afterwards
- **Open issues:** `docs/open-issues.md`

## Layout

- `skills/<category>/<name>/SKILL.md` holds the skill and `agents/openai.yaml`
  beside it the name Codex shows.
- `docs/<category>/<name>.md` is the guide for people: What it does, When to
  reach for it, Common questions, It's working if.
- Each skill is listed in `README.md` and in `.claude-plugin/plugin.json`.
- `docs/working-rules.md` holds facts and rules for projects to copy into their
  own guidance. It is not a skill's guide, and the skill works without it.
  Its text to copy stays within 4 KiB (`scripts/check.py`).
- `evals/` holds trials, each folder with a README: whole tasks in an invented
  project for `implement-and-verify`, and short cases for single rules of any
  skill.

## Writing a skill

- It works in any project and language. Commands, paths and limits belong in a
  project's own Project Facts.
- Every line changes what an agent does. Leave out what it already does well.
- Keep a skill under 100 lines and its description under 300 characters, with
  when to use it and when not to.
- Name in the description the situations, requests or errors that should trigger
  the skill, not its topic: "Use when asked to change code or behavior in a
  repository", not "Helps with code".
- Before adding a skill, look for one that covers the same situation: extend it
  for a new case of the same problem, and add a new skill only for a different
  problem.
- Raise `version` in `.claude-plugin/plugin.json` when a published skill changes,
  since installed copies update by it.
