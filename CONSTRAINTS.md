# Constraints

Last reviewed: 2026-12-07 (draft)

Read this file before writing code. Do not weaken it to make a change pass.

## Always enforced

- No new suppression comments: `# noqa`, `# type: ignore`, `# pragma: no cover`
- No unimplemented stubs: `raise NotImplementedError`, bare `except: pass`
- No skipped or deleted tests without a reason in the commit message
- No secrets in source; tests never call the live Birdeye API

## Checks run by command

| Dimension | Rule | Checked by | Runs at |
|---|---|---|---|
| Types | Zero mypy errors | `uv run mypy .` | every commit, CI |
| Lint/format | Zero errors | `make lint-all` (black, isort, ruff, mypy) | every commit, CI |
| Tests | All pass | `uv run pytest tests/` | every commit, CI |
| Coverage | Coverage stays at 100% (415 statements today). CI fails the build only below 75%, the `fail_under` value in `pyproject.toml`. | `uv run pytest --cov=birdeyepy/ tests/` | task end, CI |
| Docs | Sphinx build succeeds | `make sphinx` | task end, CI |

## Measured, not yet enforced

| Metric | Today | Direction |
|---|---|---|
| Project coverage | 100% | must not fall |

## Exceptions

None.
