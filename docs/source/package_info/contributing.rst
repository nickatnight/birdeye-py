Contributing to BirdEye Python
==============================

BirdEye Python is an open-source project and contributions are always welcome. The project has strict linting rules, so please be sure to follow existing patterns and conventions.


Setting Up Your Development Environment
---------------------------------------

.. note::

    This section assumes you have Python 3.11 or newer and the `uv <https://docs.astral.sh/uv/getting-started/installation/>`_ package manager, version 0.12.23 or newer, installed. To see your version, run ``uv --version``. To upgrade, run ``uv self update``. If you installed uv with another package manager, upgrade it there instead, for example with ``brew upgrade uv``.

    With uv 0.6.0 through 0.12.22, uv commands in this project stop with an error. uv 0.5.x doesn't support the ``required-version`` setting in ``pyproject.toml``. It prints a parse warning and runs anyway, without checking its own version.

To get started, fork the `birdeye-py` repository on GitHub and clone your fork locally. Then, create a virtual environment and install the project dependencies:

.. code-block:: bash

    $ uv venv
    $ uv sync

CI installs dependencies with ``uv sync --locked``, which fails when ``uv.lock`` doesn't match ``pyproject.toml``. If you change ``pyproject.toml``, run ``uv lock`` and commit the updated ``uv.lock``.

Running Tests
-------------

The project uses ``pytest`` for testing. To run the test suite, use the following command:

.. code-block:: bash

    $ make test

Linting
-------

The project uses mypy for type checks and ruff for formatting, linting and import sorting. To run the same lint checks as the GitHub Actions workflow without changing any files, use the following command:

.. code-block:: bash

    $ make lint-all  # ruff format --check, ruff check, mypy

To fix what ruff can fix and reformat the code, run:

.. code-block:: bash

    $ make format

Auditing Dependencies
---------------------

CI runs pip-audit to check the runtime and dev packages in ``uv.lock`` for known vulnerabilities. CI publishes a tagged release to PyPI only after this check passes. To run the same check locally, use the following command:

.. code-block:: bash

    $ make audit

The check queries the PyPI vulnerability service, so it needs network access. It prints ``No known vulnerabilities found`` when no package in ``uv.lock`` has a known vulnerability. If it reports a package, upgrade it with ``uv lock --upgrade-package <name>`` and commit the updated ``uv.lock``.

pip-audit skips packages whose platform marker doesn't match your machine. For example, on Linux or macOS it never checks ``colorama``, whose marker is ``sys_platform == 'win32'``.
