from unittest.mock import MagicMock

import pytest

from birdeyepy.resources.token import Token
from birdeyepy.utils import BirdEyeApiUrls


def test_token_list_all_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.list_all()

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TOKEN_LIST,
        params={
            "sort_by": "v24hUSD",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
            "min_liquidity": 50,
        },
    )


def test_token_security_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.security(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_SECURITY,
        params={"address": "test"},
    )


def test_token_overview_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.overview(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_OVERVIEW,
        params={"address": "test"},
    )


def test_token_creation_info_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.creation_info(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_CREATION_INFO,
        params={"address": "test"},
    )


def test_token_trending_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.trending()

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TRENDING,
        params={
            "sort_by": "rank",
            "sort_type": "asc",
            "offset": 0,
            "limit": 10,
        },
    )


def test_token_list_all_v2_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.list_all_v2()

    # Assert
    mock_http.send.assert_called_once_with(
        method="POST",
        path=BirdEyeApiUrls.TOKEN_LIST_V2,
    )


def test_token_new_listing_api_called_with_expected_args_default() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.new_listing(time_to=1732472285)

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_NEW_LISTING,
        params={"time_to": 1732472285},
    )


def test_token_new_listing_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.new_listing(time_to=1732472285, limit=10, meme_platform_enabled=True)

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_NEW_LISTING,
        params={"time_to": 1732472285, "limit": 10, "meme_platform_enabled": "true"},
    )


def test_token_top_traders_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.top_traders(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TOP_TRADERS,
        params={
            "address": "test",
            "time_frame": "24h",
            "sort_type": "desc",
            "sort_by": "volume",
            "offset": 0,
            "limit": 10,
        },
    )


def test_token_all_markets_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.all_markets(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_ALL_MARKETS,
        params={
            "address": "test",
            "time_frame": "24h",
            "sort_type": "desc",
            "sort_by": "liquidity",
            "offset": 0,
            "limit": 10,
        },
    )


def test_token_market_metadata_single_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.market_metadata_single(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_METADATA_SINGLE,
        params={"address": "test"},
    )


@pytest.mark.parametrize(
    "addresses,expected_params",
    [
        ("test", {"list_address": "test"}),
        (["test1", "test2"], {"list_address": "test1,test2"}),
        ("test1,test2", {"list_address": "test1,test2"}),
    ],
)
def test_token_market_metadata_multiple_api_called_with_expected_args(
    addresses: str | list[str], expected_params: dict
) -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.market_metadata_multiple(addresses=addresses)

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_METADATA_MULTIPLE,
        params=expected_params,
    )


def test_token_market_data_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.market_data(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_MARKET_DATA,
        params={"address": "test"},
    )


def test_token_trade_data_single_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.trade_data_single(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TRADE_DATA_SINGLE,
        params={"address": "test"},
    )


@pytest.mark.parametrize(
    "addresses,expected_params",
    [
        ("test", {"list_address": "test"}),
        (["test1", "test2"], {"list_address": "test1,test2"}),
        ("test1,test2", {"list_address": "test1,test2"}),
    ],
)
def test_token_trade_data_multiple_api_called_with_expected_args(
    addresses: str | list[str], expected_params: dict
) -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.trade_data_multiple(addresses=addresses)

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TRADE_DATA_MULTIPLE,
        params=expected_params,
    )


def test_token_holder_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Token(http=mock_http)
    client.holder(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_HOLDER,
        params={"address": "test", "offset": 0, "limit": 100},
    )


def test_token_list_all_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_all(max_liquidity=1_000_000.5, ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TOKEN_LIST,
        params={
            "sort_by": "v24hUSD",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
            "min_liquidity": 50,
            "max_liquidity": 1_000_000.5,
            "ui_amount_mode": "raw",
        },
    )


def test_token_security_sends_include_comma_joined() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.security(address="test", include=["holder", "risk_score_history"])

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_SECURITY,
        params={"address": "test", "include": "holder,risk_score_history"},
    )


@pytest.mark.parametrize("frames", [["1m", "90m"], "1m,90m"])
def test_token_overview_sends_every_optional_param(frames: str | list[str]) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.overview(
        address="test", frames=frames, includes="money_flow", ui_amount_mode="raw"
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_OVERVIEW,
        params={
            "address": "test",
            "frames": "1m,90m",
            "includes": "money_flow",
            "ui_amount_mode": "raw",
        },
    )


def test_token_overview_joins_includes_list() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.overview(address="test", includes=["money_flow"])

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_OVERVIEW,
        params={"address": "test", "includes": "money_flow"},
    )


def test_token_trending_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.trending(
        mode="selective",
        interval="5m",
        includes=["holder_stats", "trade_data"],
        frames=["30m", "1h"],
        ui_amount_mode="raw",
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TRENDING,
        params={
            "sort_by": "rank",
            "sort_type": "asc",
            "offset": 0,
            "limit": 10,
            "mode": "selective",
            "interval": "5m",
            "includes": "holder_stats,trade_data",
            "frames": "30m,1h",
            "ui_amount_mode": "raw",
        },
    )


def test_token_top_traders_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.top_traders(
        address="test",
        ui_amount_mode="raw",
        wallet_tags=["sniper", "smart_trader"],
        get_holders_networth=True,
        min_volume=1.5,
        max_volume=2.5,
        min_volume_usd=10,
        max_volume_usd=20,
        min_trade=0,
        max_trade=50,
        min_realized_pnl=-100,
        max_realized_pnl=100,
        min_unrealized_pnl=-200,
        max_unrealized_pnl=200,
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TOP_TRADERS,
        params={
            "address": "test",
            "time_frame": "24h",
            "sort_type": "desc",
            "sort_by": "volume",
            "offset": 0,
            "limit": 10,
            "ui_amount_mode": "raw",
            "wallet_tags": "sniper,smart_trader",
            "get_holders_networth": "true",
            "min_volume": 1.5,
            "max_volume": 2.5,
            "min_volume_usd": 10,
            "max_volume_usd": 20,
            "min_trade": 0,
            "max_trade": 50,
            "min_realized_pnl": -100,
            "max_realized_pnl": 100,
            "min_unrealized_pnl": -200,
            "max_unrealized_pnl": 200,
        },
    )


def test_token_market_data_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.market_data(address="test", ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_MARKET_DATA,
        params={"address": "test", "ui_amount_mode": "raw"},
    )


@pytest.mark.parametrize("frames", [["1m", "90m"], "1m,90m"])
@pytest.mark.parametrize("includes", [["money_flow"], "money_flow"])
def test_token_trade_data_single_sends_every_optional_param(
    frames: str | list[str], includes: str | list[str]
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.trade_data_single(
        address="test", frames=frames, includes=includes, ui_amount_mode="raw"
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TRADE_DATA_SINGLE,
        params={
            "address": "test",
            "frames": "1m,90m",
            "includes": "money_flow",
            "ui_amount_mode": "raw",
        },
    )


@pytest.mark.parametrize("frames", [["1m", "90m"], "1m,90m"])
@pytest.mark.parametrize("includes", [["money_flow"], "money_flow"])
def test_token_trade_data_multiple_sends_every_optional_param(
    frames: str | list[str], includes: str | list[str]
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.trade_data_multiple(
        addresses=["a", "b"],
        frames=frames,
        includes=includes,
        ui_amount_mode="raw",
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_TRADE_DATA_MULTIPLE,
        params={
            "list_address": "a,b",
            "frames": "1m,90m",
            "includes": "money_flow",
            "ui_amount_mode": "raw",
        },
    )


def test_token_holder_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder(
        address="test",
        token_id="42",
        mode="wallet",
        get_holder_infos=False,
        ui_amount_mode="raw",
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TOKEN_HOLDER,
        params={
            "address": "test",
            "offset": 0,
            "limit": 100,
            "token_id": "42",
            "mode": "wallet",
            "get_holder_infos": "false",
            "ui_amount_mode": "raw",
        },
    )


def test_token_price_stats_single_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.price_stats_single(address="test")

    mock_http.send.assert_called_once_with(
        path="defi/v3/price/stats/single", params={"address": "test"}
    )


@pytest.mark.parametrize("list_timeframe", [["1h", "24h"], "1h,24h"])
def test_token_price_stats_single_sends_every_optional_param(
    list_timeframe: str | list[str],
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.price_stats_single(
        address="test", list_timeframe=list_timeframe, ui_amount_mode="both"
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/price/stats/single",
        params={
            "address": "test",
            "list_timeframe": "1h,24h",
            "ui_amount_mode": "both",
        },
    )


@pytest.mark.parametrize("addresses", [["a", "b"], "a,b"])
def test_token_price_stats_multiple_sends_required_params_only(
    addresses: str | list[str],
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.price_stats_multiple(addresses=addresses)

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/price/stats/multiple",
        json={"list_address": "a,b"},
        params={},
    )


def test_token_price_stats_multiple_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.price_stats_multiple(
        addresses=["a", "b"], list_timeframe=["1h", "24h"], ui_amount_mode="raw"
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/price/stats/multiple",
        json={"list_address": "a,b"},
        params={"list_timeframe": "1h,24h", "ui_amount_mode": "raw"},
    )


@pytest.mark.parametrize("addresses", [["a", "b"], "a,b"])
def test_token_market_data_multiple_sends_required_params_only(
    addresses: str | list[str],
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.market_data_multiple(addresses=addresses)

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/market-data/multiple", params={"list_address": "a,b"}
    )


def test_token_market_data_multiple_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.market_data_multiple(addresses=["a", "b"], ui_amount_mode="scaled")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/market-data/multiple",
        params={"list_address": "a,b", "ui_amount_mode": "scaled"},
    )


def test_token_exit_liquidity_sends_base_chain_header() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.exit_liquidity(address="test")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/exit-liquidity",
        params={"address": "test"},
        headers={"x-chain": "base"},
    )


@pytest.mark.parametrize("addresses", [["a", "b"], "a,b"])
def test_token_exit_liquidity_multiple_sends_base_chain_header(
    addresses: str | list[str],
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.exit_liquidity_multiple(addresses=addresses)

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/exit-liquidity/multiple",
        params={"list_address": "a,b"},
        headers={"x-chain": "base"},
    )


def test_token_all_time_trades_single_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.all_time_trades_single(address="test", time_frame="24h")

    mock_http.send.assert_called_once_with(
        path="defi/v3/all-time/trades/single",
        params={"address": "test", "time_frame": "24h"},
    )


def test_token_all_time_trades_single_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.all_time_trades_single(
        address="test", time_frame="alltime", ui_amount_mode="both"
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/all-time/trades/single",
        params={"address": "test", "time_frame": "alltime", "ui_amount_mode": "both"},
    )


@pytest.mark.parametrize("addresses", [["a", "b"], "a,b"])
def test_token_all_time_trades_multiple_sends_query_only_post(
    addresses: str | list[str],
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.all_time_trades_multiple(addresses=addresses, time_frame="7d")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/all-time/trades/multiple",
        params={"list_address": "a,b", "time_frame": "7d"},
    )
    assert "json" not in mock_http.send.call_args.kwargs


def test_token_all_time_trades_multiple_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.all_time_trades_multiple(
        addresses=["a", "b"], time_frame="1y", ui_amount_mode="raw"
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/all-time/trades/multiple",
        params={"list_address": "a,b", "time_frame": "1y", "ui_amount_mode": "raw"},
    )


def test_token_fee_single_sends_solana_chain_header() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.fee_single(address="test")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/fee/single",
        params={"address": "test"},
        headers={"x-chain": "solana"},
    )


@pytest.mark.parametrize("interval", [["24h", "1h"], "24h,1h"])
def test_token_fee_single_sends_every_optional_param(
    interval: str | list[str],
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.fee_single(address="test", interval=interval)

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/fee/single",
        params={"address": "test", "interval": "24h,1h"},
        headers={"x-chain": "solana"},
    )


@pytest.mark.parametrize("addresses", [["a", "b"], "a,b"])
def test_token_fee_multiple_sends_solana_chain_header(
    addresses: str | list[str],
) -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.fee_multiple(addresses=addresses)

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/fee/multiple",
        params={"list_address": "a,b"},
        headers={"x-chain": "solana"},
    )


def test_token_fee_multiple_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.fee_multiple(addresses=["a", "b"], interval=["alltime", "5m"])

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/fee/multiple",
        params={"list_address": "a,b", "interval": "alltime,5m"},
        headers={"x-chain": "solana"},
    )


def test_token_meme_detail_single_sends_address_without_chain_header() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.meme_detail_single(address="test")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/meme/detail/single",
        params={"address": "test"},
    )


def test_token_list_v3_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_v3(sort_by="liquidity", sort_type="desc")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/list",
        params={"sort_by": "liquidity", "sort_type": "desc"},
    )


def test_token_list_v3_sends_every_named_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_v3(
        sort_by="market_cap",
        sort_type="asc",
        platform_name="pump.fun",
        offset=100,
        limit=50,
        ui_amount_mode="raw",
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/list",
        params={
            "sort_by": "market_cap",
            "sort_type": "asc",
            "platform_name": "pump.fun",
            "offset": 100,
            "limit": 50,
            "ui_amount_mode": "raw",
        },
    )


def test_token_list_v3_sends_range_filters_that_are_set() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_v3(
        sort_by="liquidity",
        sort_type="desc",
        min_liquidity=1000,
        max_market_cap=5_000_000.5,
        min_holder=None,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/list",
        params={
            "sort_by": "liquidity",
            "sort_type": "desc",
            "min_liquidity": 1000,
            "max_market_cap": 5_000_000.5,
        },
    )


def test_token_list_v3_rejects_a_filter_without_min_or_max_prefix() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    with pytest.raises(TypeError):
        client.list_v3(sort_by="liquidity", sort_type="desc", platfrom_name="x")

    mock_http.send.assert_not_called()


def test_token_list_v3_scroll_sends_no_params_without_args() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_v3_scroll()

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/list/scroll",
        params={},
    )


def test_token_list_v3_scroll_follow_up_sends_only_scroll_id() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_v3_scroll(scroll_id="abc123")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/list/scroll",
        params={"scroll_id": "abc123"},
    )


def test_token_list_v3_scroll_sends_every_named_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_v3_scroll(
        sort_by="holder",
        sort_type="asc",
        platform_name="moonshot",
        limit=5000,
        scroll_id="abc123",
        ui_amount_mode="scaled",
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/list/scroll",
        params={
            "sort_by": "holder",
            "sort_type": "asc",
            "platform_name": "moonshot",
            "limit": 5000,
            "scroll_id": "abc123",
            "ui_amount_mode": "scaled",
        },
    )


def test_token_list_v3_scroll_sends_range_filters_that_are_set() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.list_v3_scroll(
        sort_by="liquidity",
        sort_type="desc",
        min_volume_24h_usd=250.5,
        max_fdv=1_000_000,
        min_holder=None,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/list/scroll",
        params={
            "sort_by": "liquidity",
            "sort_type": "desc",
            "min_volume_24h_usd": 250.5,
            "max_fdv": 1_000_000,
        },
    )


def test_token_list_v3_scroll_rejects_a_filter_without_min_or_max_prefix() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    with pytest.raises(TypeError):
        client.list_v3_scroll(sort_by="liquidity", sort_type="desc", offset=10)

    mock_http.send.assert_not_called()


def test_token_meme_list_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.meme_list(sort_by="progress_percent", sort_type="desc")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/meme/list",
        params={"sort_by": "progress_percent", "sort_type": "desc"},
    )


def test_token_meme_list_sends_every_named_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.meme_list(
        sort_by="creation_time",
        sort_type="asc",
        source="pump_dot_fun",
        creator="creator-address",
        platform_id="platform-program",
        graduated=True,
        offset=20,
        limit=10,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/meme/list",
        params={
            "sort_by": "creation_time",
            "sort_type": "asc",
            "source": "pump_dot_fun",
            "creator": "creator-address",
            "platform_id": "platform-program",
            "graduated": "true",
            "offset": 20,
            "limit": 10,
        },
    )


def test_token_meme_list_sends_range_filters_that_are_set() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.meme_list(
        sort_by="progress_percent",
        sort_type="desc",
        min_progress_percent=80,
        max_creation_time=1_700_000_000,
        min_liquidity=None,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/meme/list",
        params={
            "sort_by": "progress_percent",
            "sort_type": "desc",
            "min_progress_percent": 80,
            "max_creation_time": 1_700_000_000,
        },
    )


def test_token_meme_list_rejects_a_filter_without_min_or_max_prefix() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    with pytest.raises(TypeError):
        client.meme_list(
            sort_by="progress_percent", sort_type="desc", source_name="all"
        )

    mock_http.send.assert_not_called()


def test_token_holder_batch_sends_wallet_list_as_given() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_batch(wallets=["w1", "w2"], token_address="tok")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/holder/batch",
        json={"wallets": ["w1", "w2"], "token_address": "tok"},
        params={},
        headers={"x-chain": "solana"},
    )


def test_token_holder_batch_splits_comma_separated_wallets_into_a_list() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_batch(wallets="w1, w2,", token_address="tok")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/holder/batch",
        json={"wallets": ["w1", "w2"], "token_address": "tok"},
        params={},
        headers={"x-chain": "solana"},
    )


def test_token_holder_batch_sends_a_wallet_tuple_as_given() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_batch(wallets=("w1", "w2"), token_address="tok")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/holder/batch",
        json={"wallets": ("w1", "w2"), "token_address": "tok"},
        params={},
        headers={"x-chain": "solana"},
    )


def test_token_holder_batch_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_batch(wallets=["w1"], token_address="tok", ui_amount_mode="scaled")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/holder/batch",
        json={"wallets": ["w1"], "token_address": "tok"},
        params={"ui_amount_mode": "scaled"},
        headers={"x-chain": "solana"},
    )


def test_token_holder_profile_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_profile(token_address="tok")

    mock_http.send.assert_called_once_with(
        path="token/v1/holder-profile", params={"token_address": "tok"}
    )


def test_token_holder_profile_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_profile(
        token_address="tok",
        interval="1h",
        ui_amount_mode="scaled",
        include_zero_balance=True,
    )

    mock_http.send.assert_called_once_with(
        path="token/v1/holder-profile",
        params={
            "token_address": "tok",
            "interval": "1h",
            "ui_amount_mode": "scaled",
            "include_zero_balance": "true",
        },
    )


def test_token_holder_positions_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_positions(token_address="tok")

    mock_http.send.assert_called_once_with(
        path="token/v1/holder-positions", params={"token_address": "tok"}
    )


def test_token_holder_positions_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_positions(
        token_address="tok",
        labels=["sniper", "kol"],
        sort_by="amount",
        order_type="asc",
        ui_amount_mode="raw",
        include_zero_balance=True,
        offset=10,
        limit=50,
    )

    mock_http.send.assert_called_once_with(
        path="token/v1/holder-positions",
        params={
            "token_address": "tok",
            "labels": "sniper,kol",
            "sort_by": "amount",
            "order_type": "asc",
            "ui_amount_mode": "raw",
            "include_zero_balance": "true",
            "offset": 10,
            "limit": 50,
        },
    )


def test_token_first_buyers_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.first_buyers(token_address="tok")

    mock_http.send.assert_called_once_with(
        path="token/v1/first-buyers", params={"token_address": "tok"}
    )


def test_token_first_buyers_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.first_buyers(token_address="tok", offset=100, limit=100)

    mock_http.send.assert_called_once_with(
        path="token/v1/first-buyers",
        params={"token_address": "tok", "offset": 100, "limit": 100},
    )


def test_token_wallet_tags_tracker_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.wallet_tags_tracker(token_address="tok", time_from=1_700_000_000)

    mock_http.send.assert_called_once_with(
        path="token/v1/wallet-tags-tracker",
        params={"token_address": "tok", "time_from": 1_700_000_000},
        headers={"x-chain": "solana"},
    )


def test_token_wallet_tags_tracker_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.wallet_tags_tracker(
        token_address="tok",
        time_from=1_700_000_000,
        time_to=1_700_086_400,
        time_frame="1h",
        tags=["dev", "kol"],
        top_10_holder=True,
        include_tag_combinations=True,
    )

    mock_http.send.assert_called_once_with(
        path="token/v1/wallet-tags-tracker",
        params={
            "token_address": "tok",
            "time_from": 1_700_000_000,
            "time_to": 1_700_086_400,
            "time_frame": "1h",
            "tags": "dev,kol",
            "top_10_holder": "true",
            "include_tag_combinations": "true",
        },
        headers={"x-chain": "solana"},
    )


def test_token_wallet_tags_tracker_details_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.wallet_tags_tracker_details(
        token_address="tok", time_from=1_700_000_000, time_frame="1D"
    )

    mock_http.send.assert_called_once_with(
        path="token/v1/wallet-tags-tracker/details",
        params={"token_address": "tok", "time_from": 1_700_000_000, "time_frame": "1D"},
        headers={"x-chain": "solana"},
    )


def test_token_wallet_tags_tracker_details_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.wallet_tags_tracker_details(
        token_address="tok",
        time_from=1_700_000_000,
        time_frame="1D",
        time_to=1_700_086_400,
        tags=["sniper", "smart_trader"],
        wallets=["w1", "w2"],
        min_volume_usd=12.5,
        top_10_holder=True,
        limit_wallet=50,
        limit_bucket=300,
    )

    mock_http.send.assert_called_once_with(
        path="token/v1/wallet-tags-tracker/details",
        params={
            "token_address": "tok",
            "time_from": 1_700_000_000,
            "time_frame": "1D",
            "time_to": 1_700_086_400,
            "tags": "sniper,smart_trader",
            "wallets": "w1,w2",
            "min_volume_usd": 12.5,
            "top_10_holder": "true",
            "limit_wallet": 50,
            "limit_bucket": 300,
        },
        headers={"x-chain": "solana"},
    )


def test_token_holder_distribution_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_distribution(token_address="tok")

    mock_http.send.assert_called_once_with(
        path="holder/v1/distribution",
        params={"token_address": "tok"},
        headers={"x-chain": "solana"},
    )


def test_token_holder_distribution_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_distribution(
        token_address="tok",
        address_type="token_account",
        mode="percent",
        top_n=25,
        min_percent=0.5,
        max_percent=10.0,
        include_list=True,
        offset=50,
        limit=50,
    )

    mock_http.send.assert_called_once_with(
        path="holder/v1/distribution",
        params={
            "token_address": "tok",
            "address_type": "token_account",
            "mode": "percent",
            "top_n": 25,
            "min_percent": 0.5,
            "max_percent": 10.0,
            "include_list": "true",
            "offset": 50,
            "limit": 50,
        },
        headers={"x-chain": "solana"},
    )


def test_token_holder_chart_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_chart(token_address="tok")

    mock_http.send.assert_called_once_with(
        path="token/v1/holder/chart",
        params={"token_address": "tok"},
        headers={"x-chain": "solana"},
    )


def test_token_holder_chart_sends_times_as_from_and_to() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.holder_chart(
        token_address="tok",
        chart_type="1m",
        from_time=1_700_000_000,
        to_time=1_700_086_400,
        mode="no_fill",
        percent_mode="previous",
        count=100,
    )

    mock_http.send.assert_called_once_with(
        path="token/v1/holder/chart",
        params={
            "token_address": "tok",
            "chart_type": "1m",
            "from": 1_700_000_000,
            "to": 1_700_086_400,
            "mode": "no_fill",
            "percent_mode": "previous",
            "count": 100,
        },
        headers={"x-chain": "solana"},
    )


def test_token_tag_holdings_chart_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.tag_holdings_chart(token_address="tok")

    mock_http.send.assert_called_once_with(
        path="token/v1/chart/tag-holdings",
        params={"token_address": "tok"},
        headers={"x-chain": "solana"},
    )


def test_token_tag_holdings_chart_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.tag_holdings_chart(
        token_address="tok",
        chart_type="1h",
        tag_type=["bundler", "sniper"],
        time_from=1_700_000_000,
        time_to=1_700_086_400,
    )

    mock_http.send.assert_called_once_with(
        path="token/v1/chart/tag-holdings",
        params={
            "token_address": "tok",
            "chart_type": "1h",
            "tag_type": "bundler,sniper",
            "time_from": 1_700_000_000,
            "time_to": 1_700_086_400,
        },
        headers={"x-chain": "solana"},
    )


def test_token_transfer_list_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.transfer_list(token_address="tok")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/transfer",
        json={"token_address": "tok"},
    )


def test_token_transfer_list_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.transfer_list(
        token_address="tok",
        token_id="42",
        action="transfer",
        sort_type="asc",
        time_from=1_700_000_000,
        time_to=1_700_086_400,
        from_amount=1.5,
        to_amount=10.0,
        from_value=2.5,
        to_value=20.0,
        from_wallet="a",
        to_wallet="b",
        cursor="next",
        limit=50,
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/transfer",
        json={
            "token_address": "tok",
            "token_id": "42",
            "action": "transfer",
            "sort_type": "asc",
            "time_from": 1_700_000_000,
            "time_to": 1_700_086_400,
            "from_amount": 1.5,
            "to_amount": 10.0,
            "from_value": 2.5,
            "to_value": 20.0,
            "from_wallet": "a",
            "to_wallet": "b",
            "cursor": "next",
            "limit": 50,
        },
    )


def test_token_transfer_total_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.transfer_total(token_address="tok")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/transfer/total",
        json={"token_address": "tok"},
    )


def test_token_transfer_total_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Token(http=mock_http)
    client.transfer_total(
        token_address="tok",
        token_id="42",
        action="burn",
        sort_type="desc",
        time_from=1_700_000_000,
        time_to=1_700_086_400,
        from_amount=1.5,
        to_amount=10.0,
        from_value=2.5,
        to_value=20.0,
        from_wallet="a",
        to_wallet="b",
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="token/v1/transfer/total",
        json={
            "token_address": "tok",
            "token_id": "42",
            "action": "burn",
            "sort_type": "desc",
            "time_from": 1_700_000_000,
            "time_to": 1_700_086_400,
            "from_amount": 1.5,
            "to_amount": 10.0,
            "from_value": 2.5,
            "to_value": 20.0,
            "from_wallet": "a",
            "to_wallet": "b",
        },
    )
