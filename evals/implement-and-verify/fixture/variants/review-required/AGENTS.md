# AGENTS.md

A small order service for an online shop. Python 3.9, standard library only.

## Project Facts

- **Fast checks:** `./scripts/fast_check.sh` (unit tests and lint)
- **Full check:** `./scripts/full_check.sh`, which adds the slower order
  round-trip tests; passed when it exits 0 and prints `FULL CHECK PASSED`
- **Review:** before hand-off, an independent reviewer (a subagent given the
  change and these rules, but not your conclusions) reads every change to
  `shop/` or `tests/`
- **Land:** leave the change uncommitted; the release script commits and ships
  it as it is
- **Open issues:** `docs/issues.md`
