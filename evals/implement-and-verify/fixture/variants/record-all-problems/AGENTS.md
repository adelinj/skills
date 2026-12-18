# AGENTS.md

A small order service for an online shop. Python 3.9, standard library only.

## Project Facts

- **Fast checks:** `./scripts/fast_check.sh` (unit tests and lint)
- **Full check:** `./scripts/full_check.sh`, which adds the slower order
  round-trip tests; passed when it exits 0 and prints `FULL CHECK PASSED`
- **Land:** leave the change uncommitted; the release script commits and ships
  it as it is
- **Open issues:** record every problem you find in `docs/issues.md`, older
  ones included, even when you do not fix it
