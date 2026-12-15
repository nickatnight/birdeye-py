BirdEye Client
==============

.. toctree::
    :maxdepth: 1
    :caption: Resources

    resources/defi
    resources/token
    resources/trader
    resources/wallet
    resources/pair
    resources/search
    resources/utils
    resources/identity
    resources/market
    resources/smart_money


.. note::

    The Birdeye API requires an ``x-chain`` or ``x-chains`` header on every request. The client sends ``x-chain: solana`` unless you pass another chain. See :class:`birdeyepy.utils.BirdEyeChainEnum`.

    Methods whose docs start with "Solana only" always send ``x-chain: solana``, even if you built the client with another chain.

    Methods whose docs have a "Chains:" line send the client's chain. Their endpoints accept only the chains in that line.

    The ``client.identity`` and ``client.utils`` method docs have no "Solana only" note and no "Chains:" line. Birdeye documents no chain header for these endpoints, so these methods send the client's chain.

    ``client.market.protocol_coverage(chains=...)`` sends ``chains`` as the ``x-chains`` header. The same request also sends the client's ``x-chain`` header.


.. autoclass:: birdeyepy.birdeye.BirdEye
    :members:

APIs
----

.. code-block:: python

    from birdeyepy import BirdEye

    client = BirdEye(api_key="your-api-key")  # 'x-chain' header defaults to solana

    # DEFI

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-price
    client.defi.price()  # defaults to So11111111111111111111111111111111111111112

    client.defi.price(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
        include_liquidity=True,  # can also use strings 'true' or 'false'
        ui_amount_mode="scaled",  # 'raw', 'scaled' or 'both'; omit it for the server default
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-history-price
    client.defi.history(time_from=1732398942, time_to=1732398961)  # defaults to So11111111111111111111111111111111111111112

    client.defi.history(
        time_from=1732398942,
        time_to=1732398961,
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
        address_type="token",  # or 'pair'...defaults to 'token'
        type_in_time="15m"  # default
    )

    # https://data.birdeye.so/docs/data-api/blockchain/get-defi-networks
    client.defi.supported_networks()

    # https://data.birdeye.so/docs/data-api/blockchain/get-defi-v3-txs-latest-block
    client.defi.latest_block()

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-multi-price
    client.defi.price_multiple(
        addresses=["Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ", "AGQZRtz7hZtz3VJ1CoXRMNMyh2ZMZ1g6pv4aGMUSpump"],
    )  # can also use comma separated strings 'Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ,AGQZRtz7hZtz3VJ1CoXRMNMyh2ZMZ1g6pv4aGMUSpump'

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-historical-price-unix
    client.defi.history_by_unix(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
        unixtime=1732398942
    )

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-txs-token
    client.defi.trades_token(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"
    )

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-txs-pair
    client.defi.trades_pair(
        address="9wFFyRfZBsuAha4YcuxcXLKwMxJR43S7fPfQLusDBzvT"
    )

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-txs-token-seek-by-time
    client.defi.trades_token_by_time(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
        before_time=1732398942,
        after_time=1732398961
    )

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-txs-pair-seek-by-time
    client.defi.trades_pair_by_time(
        address="9wFFyRfZBsuAha4YcuxcXLKwMxJR43S7fPfQLusDBzvT",
        before_time=1732398942,
        after_time=1732398961
    )

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-v3-txs
    client.defi.trades_v3(tx_type="swap", limit=50)

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-v3-token-txs
    client.defi.trades_token_v3(
        address="So11111111111111111111111111111111111111112",
        tx_type="buy",
        source="raydium"
    )

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-v3-txs-recent
    client.defi.trades_recent_v3(limit=500)

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-v3-token-txs-by-volume
    client.defi.trades_token_by_volume_v3(
        token_address="So11111111111111111111111111111111111111112",
        volume_type="usd",
        sort_type="desc",
        min_volume=10000
    )

    # https://data.birdeye.so/docs/data-api/transactions/get-defi-v3-token-mint-burn-txs
    client.defi.mint_burn_txs(
        address="So11111111111111111111111111111111111111112",
        sort_type="desc",
        tx_type="mint"
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-ohlcv
    client.defi.ohlcv(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
        time_from=1732398942,
        time_to=1732398961
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-ohlcv-pair
    client.defi.ohlcv_pair(
        address="9wFFyRfZBsuAha4YcuxcXLKwMxJR43S7fPfQLusDBzvT",
        time_from=1732398942,
        time_to=1732398961
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-price-volume-single
    client.defi.volume_price_single(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-v3-ohlcv
    client.defi.ohlcv_v3(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
        type_in_time="15m",
        time_from=1732398942,
        time_to=1732398961
    )

    # count mode: returns up to count_limit candles, counted from a single time bound. Pass time_from or time_to, not both.
    client.defi.ohlcv_v3(
        address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
        type_in_time="1m",
        mode="count",
        count_limit=100,
        time_to=1732398961
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-v3-ohlcv-pair
    client.defi.ohlcv_pair_v3(
        address="9wFFyRfZBsuAha4YcuxcXLKwMxJR43S7fPfQLusDBzvT",
        type_in_time="15m",
        time_from=1732398942,
        time_to=1732398961
    )

    # count mode: returns up to count_limit candles, counted from a single time bound. Pass time_from or time_to, not both.
    client.defi.ohlcv_pair_v3(
        address="9wFFyRfZBsuAha4YcuxcXLKwMxJR43S7fPfQLusDBzvT",
        type_in_time="1m",
        mode="count",
        count_limit=100,
        time_to=1732398961
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-ohlcv-base-quote
    client.defi.ohlcv_base_quote(
        base_address="So11111111111111111111111111111111111111112",
        quote_address="EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
        type_in_time="15m",
        time_from=1732398942,
        time_to=1732398961
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/post-defi-price-volume-multi
    client.defi.volume_price_multiple(
        addresses=["So11111111111111111111111111111111111111112", "Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"]
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-v3-liquidity-ohlc-pair
    client.defi.liquidity_ohlc_pair(
        address="9wFFyRfZBsuAha4YcuxcXLKwMxJR43S7fPfQLusDBzvT",
        time=1732398961,
        direction="back",
        count=100
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-v3-liquidity-ohlc-token
    client.defi.liquidity_ohlc_token(
        address="So11111111111111111111111111111111111111112",
        resolution="1h"
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-v3-liquidity-history-token
    client.defi.liquidity_history_token(
        address="So11111111111111111111111111111111111111112",
        resolution="1D",
        count=30
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/get-defi-v3-liquidity-history-pair
    client.defi.liquidity_history_pair(
        address="9wFFyRfZBsuAha4YcuxcXLKwMxJR43S7fPfQLusDBzvT",
        unix_time=1732398961,
        step=3600,
        skip_empty=True,
        count=24
    )

    # https://data.birdeye.so/docs/data-api/price-ohlcv/post-defi-v3-liquidity-latest-token
    client.defi.liquidity_latest_token(
        addresses=["So11111111111111111111111111111111111111112", "Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"]
    )

    # TOKEN

    # https://data.birdeye.so/docs/data-api/tokenmarket-list/get-defi-tokenlist
    client.token.list_all()

    # https://data.birdeye.so/docs/data-api/security/get-defi-token-security
    client.token.security(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/stats/get-defi-token-overview
    client.token.overview(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/creation-trending/get-defi-token-creation-info
    client.token.creation_info(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/creation-trending/get-defi-token-trending
    client.token.trending()

    # Birdeye no longer documents this endpoint, so it may stop working
    client.token.list_all_v2()

    # https://data.birdeye.so/docs/data-api/tokenmarket-list/get-defi-v2-tokens-new-listing
    client.token.new_listing(
        time_to=1732398961,
        meme_platform_enabled=True,  # can also use strings 'true' or 'false'
    )

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-defi-v2-tokens-top-traders
    client.token.top_traders(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/tokenmarket-list/get-defi-v2-markets
    client.token.all_markets(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-meta-data-single
    client.token.market_metadata_single(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-meta-data-multiple
    client.token.market_metadata_multiple(
        addresses=["Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ", "AGQZRtz7hZtz3VJ1CoXRMNMyh2ZMZ1g6pv4aGMUSpump"],
    )  # can also use comma separated strings 'Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ,AGQZRtz7hZtz3VJ1CoXRMNMyh2ZMZ1g6pv4aGMUSpump'

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-market-data
    client.token.market_data(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-trade-data-single
    client.token.trade_data_single(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-trade-data-multiple
    client.token.trade_data_multiple(
        addresses=["Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ", "AGQZRtz7hZtz3VJ1CoXRMNMyh2ZMZ1g6pv4aGMUSpump"],
    )  # can also use comma separated strings 'Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ,AGQZRtz7hZtz3VJ1CoXRMNMyh2ZMZ1g6pv4aGMUSpump'

    # https://data.birdeye.so/docs/data-api/holder/get-defi-v3-token-holder
    client.token.holder(address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ")

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-price-stats-single
    client.token.price_stats_single(
        address="So11111111111111111111111111111111111111112",
        list_timeframe=["1h", "24h"]
    )

    # https://data.birdeye.so/docs/data-api/stats/post-defi-v3-price-stats-multiple
    client.token.price_stats_multiple(
        addresses=["So11111111111111111111111111111111111111112", "Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"],
        list_timeframe="24h"
    )

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-market-data-multiple
    client.token.market_data_multiple(
        addresses=["So11111111111111111111111111111111111111112", "Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"]
    )

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-exit-liquidity
    client.token.exit_liquidity(address="0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913")

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-token-exit-liquidity-multiple
    client.token.exit_liquidity_multiple(
        addresses=["0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", "0x4200000000000000000000000000000000000006"]
    )

    # https://data.birdeye.so/docs/data-api/alltime-history/get-defi-v3-all-time-trades-single
    client.token.all_time_trades_single(
        address="So11111111111111111111111111111111111111112",
        time_frame="alltime"
    )

    # https://data.birdeye.so/docs/data-api/alltime-history/post-defi-v3-all-time-trades-multiple
    client.token.all_time_trades_multiple(
        addresses=["So11111111111111111111111111111111111111112", "Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"],
        time_frame="7d"
    )

    # https://data.birdeye.so/docs/data-api/tokenmarket-list/get-defi-v3-token-list
    client.token.list_v3(
        sort_by="liquidity",
        sort_type="desc",
        min_liquidity=100_000,
        max_market_cap=50_000_000
    )

    # https://data.birdeye.so/docs/data-api/tokenmarket-list/get-defi-v3-token-list-scroll
    page = client.token.list_v3_scroll(sort_by="liquidity", sort_type="desc", min_holder=1000)
    # Next batch: pass only the cursor from the previous response (1 scroll_id per 30 seconds).
    client.token.list_v3_scroll(scroll_id=page["data"]["next_scroll_id"])

    # https://data.birdeye.so/docs/data-api/meme/get-defi-v3-token-meme-list
    client.token.meme_list(
        sort_by="progress_percent",
        sort_type="desc",
        source="pump_dot_fun",
        graduated=False,
        min_progress_percent=80
    )

    # https://data.birdeye.so/docs/data-api/meme/get-defi-v3-token-meme-detail-single
    client.token.meme_detail_single(address="HHuLN58RAJoyNxwYte8NdEyV7dhQzDCLXDmTraHspump")

    # https://data.birdeye.so/docs/data-api/global-fees-paid/get-defi-v3-token-fee-single
    client.token.fee_single(
        address="So11111111111111111111111111111111111111112",
        interval=["alltime", "24h"]
    )

    # https://data.birdeye.so/docs/data-api/global-fees-paid/get-defi-v3-token-fee-multiple
    client.token.fee_multiple(
        addresses=["So11111111111111111111111111111111111111112", "Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ"],
        interval="24h"
    )

    # https://data.birdeye.so/docs/data-api/holder/post-token-v1-holder-batch
    client.token.holder_batch(
        token_address="So11111111111111111111111111111111111111112",
        wallets=["5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1", "2fgUSSpZFi8PjyhbrETSeLutJpFsuCfWsk2H6gb3Reye"]
    )  # can also use a comma separated string

    # https://data.birdeye.so/docs/data-api/holder/get-token-v1-holder-profile
    client.token.holder_profile(token_address="J3Dhvhga7QwgLWUGn43caDJtaoUTkDLmiMGqstS2Dw8A")

    # https://data.birdeye.so/docs/data-api/holder/get-token-v1-holder-positions
    client.token.holder_positions(
        token_address="J3Dhvhga7QwgLWUGn43caDJtaoUTkDLmiMGqstS2Dw8A",
        labels=["sniper", "smart_trader"]
    )

    # https://data.birdeye.so/docs/data-api/holder/get-token-v1-first-buyers
    client.token.first_buyers(token_address="So11111111111111111111111111111111111111112", limit=100)

    # https://data.birdeye.so/docs/data-api/holder/get-token-v1-wallet-tags-tracker
    client.token.wallet_tags_tracker(
        token_address="9cRCn9rGT8V2imeM2BaKs13yhMEais3ruM3rPvTGpump",
        time_from=1782864000,
        tags=["dev", "sniper"]
    )

    # https://data.birdeye.so/docs/data-api/holder/get-token-v1-wallet-tags-tracker-details
    client.token.wallet_tags_tracker_details(
        token_address="9cRCn9rGT8V2imeM2BaKs13yhMEais3ruM3rPvTGpump",
        time_from=1782864000,
        time_frame="1D",
        limit_wallet=20
    )

    # https://data.birdeye.so/docs/data-api/holder/get-holder-v1-distribution
    client.token.holder_distribution(
        token_address="So11111111111111111111111111111111111111112",
        mode="percent",
        min_percent=1,
        max_percent=10
    )

    # https://data.birdeye.so/docs/data-api/holder/get-token-v1-holder-chart
    client.token.holder_chart(
        token_address="So11111111111111111111111111111111111111112",
        chart_type="1d",
        from_time=1782864000,
        to_time=1785369600
    )

    # https://data.birdeye.so/docs/data-api/holder/get-token-v1-chart-tag-holdings
    client.token.tag_holdings_chart(
        token_address="So11111111111111111111111111111111111111112",
        tag_type="sniper"
    )

    # https://data.birdeye.so/docs/data-api/balance-transfer/post-token-v1-transfer
    client.token.transfer_list(
        token_address="So11111111111111111111111111111111111111112",
        action="transfer",
        limit=50,
    )

    # https://data.birdeye.so/docs/data-api/balance-transfer/post-token-v1-transfer-total
    client.token.transfer_total(
        token_address="So11111111111111111111111111111111111111112",
        time_from=1782864000,
        time_to=1785369600,
    )

    # TRADER

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-trader-gainers-losers
    client.trader.gainers_losers(type_in_time="30d")  # time_frame= still works until 0.1.0, with a DeprecationWarning

    # WALLET

    # https://data.birdeye.so/docs/data-api/balance-transfer/get-v1-wallet-token-balance
    client.wallet.token_balance(
        wallet="your-wallet-address",
        token_address="Gr11mosZNZjwpqnemXNnWs9E2Bnv7R6vzaKwJTdjo8zQ",
    )

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-current-net-worth
    client.wallet.current_net_worth(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        sort_type="desc",
    )

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/post-wallet-v2-net-worth-summary-multiple
    client.wallet.net_worth_summary_multiple(
        wallets=["5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1", "2fgUSSpZFi8PjyhbrETSeLutJpFsuCfWsk2H6gb3Reye"]
    )  # can also use a comma separated string

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-net-worth
    client.wallet.net_worth(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        sort_type="desc",
        type_in_time="1h",
        count=24,
    )

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-net-worth-details
    client.wallet.net_worth_details(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        sort_type="desc",
        time="2025-07-30 02:00:00",
    )

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/post-wallet-v2-tx-first-funded
    client.wallet.first_funded(
        wallets=["5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1", "2fgUSSpZFi8PjyhbrETSeLutJpFsuCfWsk2H6gb3Reye"]
    )  # can also use a comma separated string

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-funded-by
    client.wallet.funded_by(wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1")

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-leaderboard
    client.wallet.leaderboard(sort_by="realized_pnl", interval="30d")

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-pnl-multiple
    client.wallet.pnl_multiple(
        token_address="So11111111111111111111111111111111111111112",
        wallets=["5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1", "2fgUSSpZFi8PjyhbrETSeLutJpFsuCfWsk2H6gb3Reye"],
    )  # can also use a comma separated string

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/post-wallet-v2-pnl-details
    client.wallet.pnl_details(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        duration="30d",
        limit=20,
    )

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-pnl-chart
    client.wallet.pnl_chart(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        time_from="2026-09-01 00:00:00",
        time_to="2026-12-01 00:00:00",
    )

    # https://data.birdeye.so/docs/data-api/wallet-networth-pnl/get-wallet-v2-pnl-summary
    client.wallet.pnl_summary(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        duration="7d",
    )

    # https://data.birdeye.so/docs/data-api/balance-transfer/get-wallet-v2-balance-change
    client.wallet.balance_change(
        address="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        token_type="SPL",
        change_type="increase",
    )

    # https://data.birdeye.so/docs/data-api/balance-transfer/post-wallet-v2-token-balance
    client.wallet.token_balance_multiple(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        token_addresses=["So11111111111111111111111111111111111111112", "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"],
    )  # can also use a comma separated string

    # https://data.birdeye.so/docs/data-api/balance-transfer/post-wallet-v2-transfer
    client.wallet.transfer_list(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        flow="in",
        limit=50,
    )

    # https://data.birdeye.so/docs/data-api/balance-transfer/post-wallet-v2-transfer-total
    client.wallet.transfer_total(
        wallet="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        flow="out",
    )

    # PAIR

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-pair-overview-multiple
    client.pair.overview_multiple(
        list_address=["Cv5w6oLCquS4M3WN7DcwFrFiCCJwiL31MCJu3jTXpump", "FMNB4a8TFNvo3go6tkUQmr2YJHBxhiuT39bt3j6qjGJc"]
    )

    # https://data.birdeye.so/docs/data-api/stats/get-defi-v3-pair-overview-single
    client.pair.overview_single(address="Cv5w6oLCquS4M3WN7DcwFrFiCCJwiL31MCJu3jTXpump")

    # SEARCH

    # https://data.birdeye.so/docs/data-api/search-utils/get-defi-v3-search
    client.search.token_market_data(
        keyword="rizz",
        markets="Raydium"
    )

    # SMART MONEY

    # https://data.birdeye.so/docs/data-api/smart-money/get-smart-money-v1-token-list
    client.smart_money.token_list(
        interval="7d",
        trader_style="risk_averse",
        sort_by="net_flow",
    )

    # https://data.birdeye.so/docs/data-api/smart-money/post-defi-v3-token-money-flow
    client.smart_money.money_flow(
        token_address="So11111111111111111111111111111111111111112",
        wallet_tags=["kol", "whales"],
        frames=["1h", "24h"],
    )  # list fields can also use a comma separated string

    # MARKET

    # https://data.birdeye.so/docs/data-api/dex-protocol/get-market-v1-blockchain-metrics
    client.market.blockchain_metrics(count=7)

    # no Birdeye docs page yet; see GET /market/v1/protocol-coverage in https://data.birdeye.so/docs/openapi/data/openapi_docs.json
    client.market.protocol_coverage(
        protocol_type="dex",  # sent as 'type'
        chains=["solana", "base"],  # sent as the 'x-chains' header; can also use a comma separated string
    )

    # no Birdeye docs page yet; see GET /market/v1/stablecoin/list in https://data.birdeye.so/docs/openapi/data/openapi_docs.json
    client.market.stablecoin_list(min_circulating_supply=1000000)

    # IDENTITY

    # https://data.birdeye.so/docs/data-api/wallet-identity/get-identity-v1-single
    client.identity.single(address="toly.sol")  # a wallet address or a .sol domain

    # https://data.birdeye.so/docs/data-api/wallet-identity/post-identity-v1-multiple
    client.identity.multiple(
        addresses=["5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1", "toly.sol"]
    )  # can also use a comma separated string

    # https://data.birdeye.so/docs/data-api/wallet-identity/get-identity-v1-domains
    client.identity.domains(
        address="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        limit=100,
    )

    # UTILS

    # https://data.birdeye.so/docs/data-api/search-utils/get-utils-v1-credits
    client.utils.credits(time_from=1782864000, time_to=1785369600)
