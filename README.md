# birdeye-py
<p align="center">
    <a href="https://github.com/nickatnight/birdeye-py/actions">
        <img alt="GitHub Actions status" src="https://github.com/nickatnight/birdeye-py/actions/workflows/main.yml/badge.svg">
    </a>
    <a href="https://codecov.io/gh/nickatnight/birdeye-py">
        <img alt="Coverage" src="https://codecov.io/gh/nickatnight/birdeye-py/branch/main/graph/badge.svg?token=QKVhAbDk1g"/>
    </a>
    <a href="https://pypi.org/project/birdeye-py/">
        <img alt="PyPi Shield" src="https://img.shields.io/pypi/v/birdeye-py">
    </a>
    <a href="https://www.python.org/downloads/">
        <img alt="Python Versions Shield" src="https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white">
    </a>
    <a href="https://birdeye-py.readthedocs.io/en/stable/"><img alt="Read The Docs Badge" src="https://img.shields.io/readthedocs/birdeye-py"></a>
    <a href="https://pypistats.org/packages/birdeye-py">
        <img alt="Download Shield" src="https://img.shields.io/pypi/dm/birdeye-py">
    </a>
    <a href="https://github.com/nickatnight/birdeye-py/blob/main/LICENSE">
        <img alt="License Shield" src="https://img.shields.io/github/license/nickatnight/birdeye-py">
    </a>
</p>

## Features
- 🪙 **BirdEye** Supports all BirdEye data services [apis](https://data.birdeye.so/docs/getting-started).
- ♻️ **Retry Strategy** Sensible defaults to reliably retry/back-off fetching data from the api
- ✏️ **Code Formatting** Fully typed with [mypy](https://mypy-lang.org/) and code formatters [black](https://github.com/psf/black) / [isort](https://pycqa.github.io/isort/)
- ⚒️ **Modern tooling** using [uv](https://docs.astral.sh/uv/), [ruff](https://docs.astral.sh/ruff/), and [pre-commit](https://pre-commit.com/)
- 📥 **GitHub Actions** CI/CD to automate [everything](.github/workflows/main.yml)
- ↩️ **Code Coverage** Fully tested using tools like [Codecov](https://about.codecov.io/)
- 🐍 **Python Support** Supports every minor [version](https://www.python.org/downloads/) from 3.11 on

## Installation
```sh
$ pip install birdeye-py
```

## Usage
```python
from birdeyepy import BirdEye

# get price of a token on the solana blockchain
client = BirdEye(api_key="your-api-key")

client.defi.price(
    address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
    include_liquidity=True,  # can also use strings 'true' or 'false'
)
```

## Documentation
See the [full documentation](https://birdeye-py.readthedocs.io/en/stable/) or the [Birdeye API docs](https://data.birdeye.so/docs/getting-started).

## Releasing
Pushing a tag publishes the package to PyPI. In [main.yml](.github/workflows/main.yml), the `build` job waits for the test matrix and builds the sdist and wheel with `uv build`. The `publish` job then uploads them with PyPI Trusted Publishing. No PyPI API token is stored in the repo.

1. Bump the version and merge the change to `main`. `uv version` updates both `pyproject.toml` and `uv.lock`:
   ```sh
   $ uv version 0.0.12
   ```
2. Pull `main` so you tag the merged commit. Tag it with the bare version, without a `v` prefix, and push the tag:
   ```sh
   $ git checkout main
   $ git pull
   $ git tag 0.0.12
   $ git push origin 0.0.12
   ```
3. In the Actions tab, check that the `publish` job passed and that the new version is on [PyPI](https://pypi.org/project/birdeye-py/). The `create-release` job waits for `publish`, so the GitHub Release appears only after the upload succeeds.

If the tag does not match the version in `pyproject.toml`, the `build` job fails before it builds anything, and nothing is uploaded. If `publish` fails partway, re-run it. It skips files that are already on PyPI. Don't move or re-push a released tag. Bump the version instead.

One-time setup:
- On pypi.org, open the `birdeye-py` project, go to Publishing, and add a GitHub trusted publisher with owner `nickatnight`, repository `birdeye-py`, workflow `main.yml`, and environment `pypi`.
- In the GitHub repo settings, create an environment named `pypi`. In the "Deployment branches" dropdown, choose "Selected branches and tags", then add a rule with ref type Tag and a pattern such as `*`. The rule blocks publishing from branches. Anyone who can push a tag can still publish, so if others have write access, turn on "Required reviewers" for the environment or add a tag ruleset that limits who can create tags.

---

If you would like to support development efforts, tips are greatly appreciated. SOL wallet address: HKmUpKBCcZGVX8RqLRcKyjYuY23hQHwnFSHXzdon4pCH
