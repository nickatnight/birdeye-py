# Constraints

Last reviewed: 2026-12-07 (draft, emgee job 001)

Read this file before writing code. Do not weaken it to make a change pass.

## Floor (always enforced)

- No new suppression comments: `# noqa`, `# type: ignore`, `# pragma: no cover`
- No unimplemented stubs: `raise NotImplementedError`, bare `except: pass`
- No skipped or deleted tests without a reason in the commit message
- No secrets in source; tests never call the live Birdeye API
- This file does not get weakened to make a change pass

## Enforced with numbers

| Dimension | Rule | Checked by | Runs at |
|---|---|---|---|
| Types | Zero mypy errors | `uv run mypy .` | every commit, CI |
| Lint/format | Zero errors | `make lint-all` (black, isort, ruff, mypy) | every commit, CI |
| Tests | All pass | `uv run pytest tests/` | every commit, CI |
| Coverage | Project coverage stays at 100% (today: 100%, 406 statements). pyproject's 75% `fail_under` remains the CI floor | `uv run pytest --cov=birdeyepy/ tests/` | task end, CI |
| Docs | Sphinx build succeeds | `make sphinx` | task end, CI |

## Measured, not yet enforced

| Metric | Today | Direction |
|---|---|---|
| Project coverage | 100% | must not fall |

## Exceptions

None.
