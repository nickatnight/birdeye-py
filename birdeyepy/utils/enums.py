class SimpleEnum:
    @classmethod
    def all(cls) -> list[str]:
        return [v for k, v in cls.__dict__.items() if not k.startswith("__")]


class BirdEyeApiUrls:
    # DEFI
    DEFI_PRICE = "defi/price"
    DEFI_TOKEN_LIST = "defi/tokenlist"
    DEFI_HISTORY_PRICE = "defi/history_price"
    DEFI_SUPPORTED_NETWORKS = "defi/networks"
    DEFI_PRICE_MULTIPLE = "defi/multi_price"
    DEFI_HISTORY_PRICE_BY_UNIX = "defi/historical_price_unix"
    DEFI_TRADES_TOKEN = "defi/txs/token"
    DEFI_TRADES_PAIR = "defi/txs/pair"
    DEFI_TRADES_TOKEN_BY_TIME = "defi/txs/token/seek_by_time"
    DEFI_TRADES_PAIR_BY_TIME = "defi/txs/pair/seek_by_time"
    DEFI_OHLCV = "defi/ohlcv"
    DEFI_OHLCV_PAIR = "defi/ohlcv/pair"
    DEFI_VOLUME_SINGLE = "defi/price_volume/single"
    DEFI_OHLCV_V3 = "defi/v3/ohlcv"
    DEFI_OHLCV_PAIR_V3 = "defi/v3/ohlcv/pair"
    DEFI_OHLCV_BASE_QUOTE = "defi/ohlcv/base_quote"
    DEFI_VOLUME_MULTIPLE = "defi/price_volume/multi"
    DEFI_LIQUIDITY_OHLC_PAIR = "defi/v3/liquidity/ohlc/pair"
    DEFI_LIQUIDITY_OHLC_TOKEN = "defi/v3/liquidity/ohlc/token"
    DEFI_LIQUIDITY_HISTORY_TOKEN = "defi/v3/liquidity/history/token"
    DEFI_LIQUIDITY_HISTORY_PAIR = "defi/v3/liquidity/history/pair"
    DEFI_LIQUIDITY_LATEST_TOKEN = "defi/v3/liquidity/latest/token"
    DEFI_TRADES_V3 = "defi/v3/txs"
    DEFI_TRADES_TOKEN_V3 = "defi/v3/token/txs"
    DEFI_TRADES_RECENT_V3 = "defi/v3/txs/recent"
    DEFI_TRADES_TOKEN_BY_VOLUME_V3 = "defi/v3/token/txs-by-volume"
    DEFI_MINT_BURN_TXS = "defi/v3/token/mint-burn-txs"
    DEFI_V3_TXS_LATEST_BLOCK = "defi/v3/txs/latest-block"

    # TRADER
    TRADER_GAINERS_LOSERS = "trader/gainers-losers"
    TRADER_SEEK_BY_TIME = "trader/txs/seek_by_time"

    # TOKEN
    TOKEN_SECURITY = "defi/token_security"
    TOKEN_OVERVIEW = "defi/token_overview"
    TOKEN_CREATION_INFO = "defi/token_creation_info"
    TOKEN_TRENDING = "defi/token_trending"
    TOKEN_LIST_V2 = "/defi/v2/tokens/all"
    TOKEN_NEW_LISTING = "defi/v2/tokens/new_listing"
    TOKEN_TOP_TRADERS = "defi/v2/tokens/top_traders"
    TOKEN_ALL_MARKETS = "/defi/v2/markets"
    TOKEN_METADATA_SINGLE = "defi/v3/token/meta-data/single"
    TOKEN_METADATA_MULTIPLE = "defi/v3/token/meta-data/multiple"
    TOKEN_MARKET_DATA = "defi/v3/token/market-data"
    TOKEN_HOLDER = "defi/v3/token/holder"
    TOKEN_TRADE_DATA_SINGLE = "defi/v3/token/trade-data/single"
    TOKEN_TRADE_DATA_MULTIPLE = "defi/v3/token/trade-data/multiple"
    TOKEN_PRICE_STATS_SINGLE = "defi/v3/price/stats/single"
    TOKEN_PRICE_STATS_MULTIPLE = "defi/v3/price/stats/multiple"
    TOKEN_MARKET_DATA_MULTIPLE = "defi/v3/token/market-data/multiple"
    TOKEN_EXIT_LIQUIDITY = "defi/v3/token/exit-liquidity"
    TOKEN_EXIT_LIQUIDITY_MULTIPLE = "defi/v3/token/exit-liquidity/multiple"
    TOKEN_ALL_TIME_TRADES_SINGLE = "defi/v3/all-time/trades/single"
    TOKEN_ALL_TIME_TRADES_MULTIPLE = "defi/v3/all-time/trades/multiple"
    TOKEN_FEE_SINGLE = "defi/v3/token/fee/single"
    TOKEN_FEE_MULTIPLE = "defi/v3/token/fee/multiple"
    TOKEN_MEME_DETAIL_SINGLE = "defi/v3/token/meme/detail/single"
    TOKEN_LIST_V3 = "defi/v3/token/list"
    TOKEN_LIST_V3_SCROLL = "defi/v3/token/list/scroll"
    TOKEN_MEME_LIST = "defi/v3/token/meme/list"
    TOKEN_HOLDER_BATCH = "token/v1/holder/batch"
    TOKEN_HOLDER_PROFILE = "token/v1/holder-profile"
    TOKEN_HOLDER_POSITIONS = "token/v1/holder-positions"
    TOKEN_FIRST_BUYERS = "token/v1/first-buyers"
    TOKEN_WALLET_TAGS_TRACKER = "token/v1/wallet-tags-tracker"
    TOKEN_WALLET_TAGS_TRACKER_DETAILS = "token/v1/wallet-tags-tracker/details"
    HOLDER_DISTRIBUTION = "holder/v1/distribution"
    TOKEN_HOLDER_CHART = "token/v1/holder/chart"
    TOKEN_TAG_HOLDINGS_CHART = "token/v1/chart/tag-holdings"
    TOKEN_TRANSFER = "token/v1/transfer"
    TOKEN_TRANSFER_TOTAL = "token/v1/transfer/total"

    # WALLET (Beta)
    WALLET_SUPPORTED_NETWORKS = "v1/wallet/list_supported_chain"
    WALLET_PORTFOLIO = "v1/wallet/token_list"
    WALLET_PORTFOLIO_MULTICHAIN = "v1/wallet/multichain_token_list"
    WALLET_TOKEN_BALANCE = "v1/wallet/token_balance"
    WALLET_TRANSACTION_HISTORY = "v1/wallet/tx_list"
    WALLET_TRANSACTION_HISTORY_MULTICHAIN = "v1/wallet/multichain_tx_list"
    WALLET_TRANSACTION_SIMULATION = "v1/wallet/simulate"
    WALLET_CURRENT_NET_WORTH = "wallet/v2/current-net-worth"
    WALLET_NET_WORTH = "wallet/v2/net-worth"
    WALLET_NET_WORTH_DETAILS = "wallet/v2/net-worth-details"
    WALLET_NET_WORTH_SUMMARY_MULTIPLE = "wallet/v2/net-worth-summary/multiple"
    WALLET_TX_FIRST_FUNDED = "wallet/v2/tx/first-funded"
    WALLET_FUNDED_BY = "wallet/v2/funded-by"
    WALLET_LEADERBOARD = "wallet/v2/leaderboard"
    WALLET_PNL_MULTIPLE = "wallet/v2/pnl/multiple"
    WALLET_PNL_DETAILS = "wallet/v2/pnl/details"
    WALLET_PNL_CHART = "wallet/v2/pnl/chart"
    WALLET_PNL_SUMMARY = "wallet/v2/pnl/summary"
    WALLET_BALANCE_CHANGE = "wallet/v2/balance-change"
    WALLET_TOKEN_BALANCE_MULTIPLE = "wallet/v2/token-balance"
    WALLET_TRANSFER = "wallet/v2/transfer"
    WALLET_TRANSFER_TOTAL = "wallet/v2/transfer/total"

    # PAIR
    PAIR_OVERVIEW_MULTIPLE = "defi/v3/pair/overview/multiple"
    PAIR_OVERVIEW_SINGLE = "defi/v3/pair/overview/single"

    # Search
    SEARCH_TOKEN_MARKET_DATA = "defi/v3/search"

    # SMART MONEY
    SMART_MONEY_TOKEN_LIST = "smart-money/v1/token/list"
    DEFI_V3_TOKEN_MONEY_FLOW = "defi/v3/token/money-flow"

    # MARKET
    MARKET_BLOCKCHAIN_METRICS = "market/v1/blockchain-metrics"
    MARKET_PROTOCOL_COVERAGE = "market/v1/protocol-coverage"
    MARKET_STABLECOIN_LIST = "market/v1/stablecoin/list"

    # IDENTITY
    IDENTITY_SINGLE = "identity/v1/single"
    IDENTITY_MULTIPLE = "identity/v1/multiple"
    IDENTITY_DOMAINS = "identity/v1/domains"

    # UTILS
    UTILS_CREDITS = "utils/v1/credits"


class BirdEyeChainEnum(SimpleEnum):
    # Solana
    SOLANA = "solana"
    ETHEREUM = "ethereum"
    BSC = "bsc"
    AVALANCHE = "avalanche"
    ARBITRUM = "arbitrum"
    OPTIMISM = "optimism"
    POLYGON = "polygon"
    BASE = "base"
    ZKSYNC = "zksync"
    SUI = "sui"
    ROBINHOOD = "robinhood"
    ARC = "arc"
    MANTLE = "mantle"
    HYPEREVM = "hyperevm"
    MONAD = "monad"
    APTOS = "aptos"
    FOGO = "fogo"
    MEGAETH = "megaeth"
