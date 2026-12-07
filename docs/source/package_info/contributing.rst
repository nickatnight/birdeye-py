Contributing to BirdEye Python
==============================

BirdEye Python is an open-source project and contributions are always welcome. The project has strict linting rules, so please be sure to follow existing patterns and conventions.


Setting Up Your Development Environment
---------------------------------------

.. note::

    This section assumes you have Python 3.11 or newer and the `uv <https://docs.astral.sh/uv/getting-started/installation/>`_ package manager installed, version 0.12.23 or newer. Check with ``uv --version``. To upgrade, run ``uv self update``, or use the package manager you installed uv with (for example ``brew upgrade uv``).

    uv 0.6.0 and later stop with an error if they are older than 0.12.23. uv 0.5.x doesn't know the ``required-version`` setting, so it prints a parse warning and carries on without checking.

To get started, fork the `birdeye-py` repository on GitHub and clone your fork locally. Then, create a virtual environment and install the project dependencies:

.. code-block:: bash

    $ uv venv
    $ uv sync

Running Tests
-------------

The project uses ``pytest`` for testing. To run the test suite, use the following command:

.. code-block:: bash

    $ make test

Linting
-------

The project uses a combination of modern tooling for linting. To run the linter, use the following command:

.. code-block:: bash

    $ make lint-all  # runs black, isort, ruff, mypy
