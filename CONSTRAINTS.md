# Constraints

Last reviewed: 2026-12-07 (draft)

Read this file before writing code. Do not weaken it to make a change pass.

## Always enforced

- No new suppression comments: `# noqa`, `# type: ignore`, `# pragma: no cover`
- No unimplemented stubs: `raise NotImplementedError`, bare `except: pass`
- No skipped or deleted tests without a reason in the commit message
- No secrets in source
- Tests never call the live Birdeye API

## Checks run by command

| Dimension | Rule | Checked by | Runs at |
|---|---|---|---|
| Types | Zero mypy errors | `uv run mypy .` | every commit, CI |
| Lint/format | Zero errors | `make lint-all` (black, isort, ruff, mypy) | every commit, CI |
| Tests | All pass | `uv run pytest tests/` | every commit, CI |
| Coverage | CI fails the build below 75% coverage, the `fail_under` value in `pyproject.toml`. | `uv run pytest --cov=birdeyepy/ tests/` | before each PR, CI |
| Docs | Sphinx build succeeds | `make sphinx` | before each PR, CI |

## Measured, not yet enforced

| Metric | Today | Direction |
|---|---|---|
| Project coverage | 100% (415 statements) | must not fall |

## Exceptions

None.
