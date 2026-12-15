Installing BirdEye Python
=========================

BirdEye Python supports Python 3.11+. The recommended way to install is via
``pip``.

.. code-block:: bash

    pip install birdeye-py

.. note::

    Depending on your system, you may need to use ``pip3`` to install packages for
    Python 3.

Or with ``uv``:

.. code-block:: bash

    uv add birdeye-py

.. warning::

    Avoid using ``sudo`` to install packages. Do you `really` trust this package?

For instructions on installing Python and pip see "The Hitchhiker's Guide to Python"
`Installation Guides <https://docs.python-guide.org/en/latest/starting/installation/>`_.

Updating BirdEye Python
-------------------------

``birdeye-py`` can be updated by running:

.. code-block:: bash

    pip install --upgrade birdeye-py

Upgrading to 1.0.0
~~~~~~~~~~~~~~~~~~

Version 1.0.0 removes four APIs that 0.0.x deprecated. Code that calls them fails
on 1.0.0, so change those calls before you upgrade.

- ``client.trader.gainers_losers(time_frame=...)`` raises ``TypeError``. Pass
  ``type_in_time=...`` instead. It takes the same values.
- ``client.defi.ohlcv(...)`` is gone. Use ``client.defi.ohlcv_v3(...)``.
  ``ohlcv_v3`` requires ``type_in_time``. Pass ``type_in_time="15m"`` to keep the
  old default.
- ``client.defi.ohlcv_pair(...)`` is gone. Use ``client.defi.ohlcv_pair_v3(...)``.
  It also requires ``type_in_time``.
- ``client.wallet.portfolio(wallet)`` is gone. Use
  ``client.wallet.current_net_worth(wallet=..., sort_type=...)``. ``wallet`` is
  keyword-only and ``sort_type`` is required.

To stay on the old APIs, pin ``birdeye-py<1.0.0``.
