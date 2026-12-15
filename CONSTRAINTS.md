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
| Types | Zero mypy errors | `uv run mypy .` | before each PR, CI |
| Lint/format | Zero errors | `make lint-all` (`ruff format --check`, `ruff check` with import sorting, mypy) | before each PR, CI |
| Tests | All pass | `uv run pytest tests/` | before each PR, CI |
| Coverage | 75% or more, the `fail_under` value in `pyproject.toml` | `uv run pytest --cov=birdeyepy/ tests/` | before each PR, CI |
| Docs | Sphinx build succeeds | `make sphinx` | before each PR, CI |
| Dependencies | No known vulnerabilities | `make audit` | before each PR, CI |

## Measured, not yet enforced

| Metric | Today | Direction |
|---|---|---|
| Coverage | 100% (532 statements) | must not fall |

## Exceptions

None.
