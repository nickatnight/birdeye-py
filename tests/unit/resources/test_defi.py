from unittest.mock import MagicMock

import requests
from requests.adapters import HTTPAdapter

from birdeyepy.resources.defi import DeFi
from birdeyepy.utils import DEFAULT_SOL_ADDRESS, BirdEyeApiUrls, RequestsClient


def test_defi_price_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.price(address="test", include_liquidity=True)

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_PRICE,
        params={"address": "test", "check_liquidity": 100, "include_liquidity": "true"},
    )


def test_defi_history_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.history(
        time_from=1,
        time_to=2,
    )

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_HISTORY_PRICE,
        params={
            "time_from": 1,
            "time_to": 2,
            "address": DEFAULT_SOL_ADDRESS,
            "address_type": "token",
            "type": "15m",
        },
    )


def test_defi_supported_networks_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.supported_networks()

    # Assert
    mock_http.send.assert_called_once_with(path=BirdEyeApiUrls.DEFI_SUPPORTED_NETWORKS)


def test_defi_price_multiple_args_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.price_multiple(addresses="test", check_liquidity=50, include_liquidity=False)

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_PRICE_MULTIPLE,
        params={
            "list_address": "test",
            "check_liquidity": 50,
            "include_liquidity": "false",
        },
    )


def test_defi_history_by_unix_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.history_by_unix(address="test", unixtime=1)

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_HISTORY_PRICE_BY_UNIX,
        params={"address": "test", "unixtime": 1},
        headers={"x-chain": "solana"},
    )


def test_defi_trades_token_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.trades_token(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_TOKEN,
        params={
            "address": "test",
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
        },
    )


def test_defi_trades_pair_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.trades_pair(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_PAIR,
        params={
            "address": "test",
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
        },
    )


def test_defi_trades_token_by_time_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.trades_token_by_time(
        address="test",
        before_time=1,
        after_time=2,
    )

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_TOKEN_BY_TIME,
        params={
            "address": "test",
            "before_time": 1,
            "after_time": 2,
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
        },
    )


def test_defi_trades_pair_by_time_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.trades_pair_by_time(
        address="test",
        before_time=1,
        after_time=2,
    )

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_PAIR_BY_TIME,
        params={
            "address": "test",
            "before_time": 1,
            "after_time": 2,
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
        },
    )


def test_defi_ohlcv_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.ohlcv(
        address="test",
        time_from=1,
        time_to=2,
    )

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_OHLCV,
        params={
            "address": "test",
            "time_from": 1,
            "time_to": 2,
            "type": "15m",
        },
    )


def test_defi_ohlcv_pair_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.ohlcv_pair(
        address="test",
        time_from=1,
        time_to=2,
    )

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_OHLCV_PAIR,
        params={
            "address": "test",
            "time_from": 1,
            "time_to": 2,
            "type": "15m",
        },
    )


def test_defi_volume_price_single_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = DeFi(http=mock_http)
    client.volume_price_single(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_VOLUME_SINGLE,
        params={"address": "test", "type": "24h"},
    )


def test_defi_price_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.price(address="test", ui_amount_mode="both")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_PRICE,
        params={"address": "test", "check_liquidity": 100, "ui_amount_mode": "both"},
    )


def test_defi_history_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.history(time_from=1, time_to=2, ui_amount_mode="scaled")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_HISTORY_PRICE,
        params={
            "time_from": 1,
            "time_to": 2,
            "address": DEFAULT_SOL_ADDRESS,
            "address_type": "token",
            "type": "15m",
            "ui_amount_mode": "scaled",
        },
    )


def test_defi_price_multiple_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.price_multiple(addresses=["a", "b"], ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_PRICE_MULTIPLE,
        params={"list_address": "a,b", "check_liquidity": 100, "ui_amount_mode": "raw"},
    )


def test_defi_history_by_unix_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.history_by_unix(address="test", unixtime=1, ui_amount_mode="both")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_HISTORY_PRICE_BY_UNIX,
        params={"address": "test", "unixtime": 1, "ui_amount_mode": "both"},
        headers={"x-chain": "solana"},
    )


def test_defi_trades_token_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_token(address="test", ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_TOKEN,
        params={
            "address": "test",
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
            "ui_amount_mode": "raw",
        },
    )


def test_defi_trades_pair_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_pair(address="test", ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_PAIR,
        params={
            "address": "test",
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
            "ui_amount_mode": "raw",
        },
    )


def test_defi_trades_token_by_time_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_token_by_time(
        address="test", before_time=1, after_time=2, ui_amount_mode="raw"
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_TOKEN_BY_TIME,
        params={
            "address": "test",
            "before_time": 1,
            "after_time": 2,
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
            "ui_amount_mode": "raw",
        },
    )


def test_defi_trades_pair_by_time_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_pair_by_time(
        address="test", before_time=1, after_time=2, ui_amount_mode="raw"
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_TRADES_PAIR_BY_TIME,
        params={
            "address": "test",
            "before_time": 1,
            "after_time": 2,
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 50,
            "ui_amount_mode": "raw",
        },
    )


def test_defi_ohlcv_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv(
        address="test",
        time_from=1,
        time_to=2,
        currency="native",
        chart_type="mcap",
        ui_amount_mode="both",
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_OHLCV,
        params={
            "address": "test",
            "time_from": 1,
            "time_to": 2,
            "type": "15m",
            "currency": "native",
            "chart_type": "mcap",
            "ui_amount_mode": "both",
        },
    )


def test_defi_volume_price_single_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.volume_price_single(address="test", ui_amount_mode="both")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.DEFI_VOLUME_SINGLE,
        params={"address": "test", "type": "24h", "ui_amount_mode": "both"},
    )


def test_defi_ohlcv_v3_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_v3(address="test", type_in_time="1m")

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv",
        params={"address": "test", "type": "1m"},
    )


def test_defi_ohlcv_v3_range_mode_sends_both_time_bounds() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_v3(address="test", type_in_time="1m", time_from=1, time_to=2)

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv",
        params={"address": "test", "type": "1m", "time_from": 1, "time_to": 2},
    )


def test_defi_ohlcv_v3_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_v3(
        address="test",
        type_in_time="1s",
        time_from=1,
        time_to=2,
        currency="native",
        chart_type="mcap",
        ui_amount_mode="both",
        mode="range",
        count_limit=10,
        padding=True,
        outlier=False,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv",
        params={
            "address": "test",
            "type": "1s",
            "time_from": 1,
            "time_to": 2,
            "currency": "native",
            "chart_type": "mcap",
            "ui_amount_mode": "both",
            "mode": "range",
            "count_limit": 10,
            "padding": "true",
            "outlier": "false",
        },
    )


def test_defi_ohlcv_pair_v3_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_pair_v3(address="pair", type_in_time="1m")

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv/pair",
        params={"address": "pair", "type": "1m"},
    )


def test_defi_ohlcv_pair_v3_range_mode_sends_both_time_bounds() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_pair_v3(address="pair", type_in_time="1m", time_from=1, time_to=2)

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv/pair",
        params={"address": "pair", "type": "1m", "time_from": 1, "time_to": 2},
    )


def test_defi_ohlcv_pair_v3_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_pair_v3(
        address="pair",
        type_in_time="15s",
        time_from=1,
        time_to=2,
        mode="range",
        count_limit=10,
        padding=False,
        outlier=True,
        inversion=True,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv/pair",
        params={
            "address": "pair",
            "type": "15s",
            "time_from": 1,
            "time_to": 2,
            "mode": "range",
            "count_limit": 10,
            "padding": "false",
            "outlier": "true",
            "inversion": "true",
        },
    )


def test_defi_ohlcv_base_quote_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_base_quote(
        base_address="base",
        quote_address="quote",
        type_in_time="1H",
        time_from=1,
        time_to=2,
    )

    mock_http.send.assert_called_once_with(
        path="defi/ohlcv/base_quote",
        params={
            "base_address": "base",
            "quote_address": "quote",
            "type": "1H",
            "time_from": 1,
            "time_to": 2,
        },
    )


def test_defi_ohlcv_base_quote_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_base_quote(
        base_address="base",
        quote_address="quote",
        type_in_time="1H",
        time_from=1,
        time_to=2,
        ui_amount_mode="scaled",
    )

    mock_http.send.assert_called_once_with(
        path="defi/ohlcv/base_quote",
        params={
            "base_address": "base",
            "quote_address": "quote",
            "type": "1H",
            "time_from": 1,
            "time_to": 2,
            "ui_amount_mode": "scaled",
        },
    )


def test_defi_volume_price_multiple_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.volume_price_multiple(addresses=["a", "b"])

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/price_volume/multi",
        json={"list_address": "a,b"},
        params={},
    )


def test_defi_volume_price_multiple_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.volume_price_multiple(
        addresses=["a", "b"], type_in_time="1h", ui_amount_mode="both"
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/price_volume/multi",
        json={"list_address": "a,b", "type": "1h"},
        params={"ui_amount_mode": "both"},
    )


def test_defi_volume_price_multiple_passes_string_addresses_through() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.volume_price_multiple(addresses="a,b")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/price_volume/multi",
        json={"list_address": "a,b"},
        params={},
    )


def test_defi_ohlcv_v3_count_mode_sends_only_the_given_time_bound() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_v3(
        address="test", type_in_time="1m", mode="count", count_limit=100, time_to=2
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv",
        params={
            "address": "test",
            "type": "1m",
            "time_to": 2,
            "mode": "count",
            "count_limit": 100,
        },
    )


def test_defi_ohlcv_pair_v3_count_mode_sends_only_the_given_time_bound() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_pair_v3(
        address="pair", type_in_time="1m", mode="count", count_limit=100, time_from=1
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv/pair",
        params={
            "address": "pair",
            "type": "1m",
            "time_from": 1,
            "mode": "count",
            "count_limit": 100,
        },
    )


def test_defi_ohlcv_v3_sends_count_limit_zero() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_v3(address="test", type_in_time="1m", count_limit=0)

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv",
        params={"address": "test", "type": "1m", "count_limit": 0},
    )


def test_defi_ohlcv_pair_v3_sends_count_limit_zero() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.ohlcv_pair_v3(address="pair", type_in_time="1m", count_limit=0)

    mock_http.send.assert_called_once_with(
        path="defi/v3/ohlcv/pair",
        params={"address": "pair", "type": "1m", "count_limit": 0},
    )


def test_defi_volume_price_multiple_sends_ui_amount_mode_without_type() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.volume_price_multiple(addresses=["a"], ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/price_volume/multi",
        json={"list_address": "a"},
        params={"ui_amount_mode": "raw"},
    )


def test_defi_liquidity_ohlc_pair_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_ohlc_pair(address="pair")

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/ohlc/pair",
        params={"address": "pair"},
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_ohlc_pair_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_ohlc_pair(address="pair", time=1, direction="forward", count=10)

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/ohlc/pair",
        params={"address": "pair", "time": 1, "direction": "forward", "count": 10},
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_ohlc_token_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_ohlc_token(address="token")

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/ohlc/token",
        params={"address": "token"},
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_ohlc_token_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_ohlc_token(
        address="token", resolution="1h", time=1, direction="forward", count=10
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/ohlc/token",
        params={
            "address": "token",
            "resolution": "1h",
            "time": 1,
            "direction": "forward",
            "count": 10,
        },
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_history_token_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_history_token(address="token")

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/history/token",
        params={"address": "token"},
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_history_token_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_history_token(
        address="token", resolution="1D", time=1, direction="forward", count=10
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/history/token",
        params={
            "address": "token",
            "resolution": "1D",
            "time": 1,
            "direction": "forward",
            "count": 10,
        },
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_history_pair_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_history_pair(address="pair")

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/history/pair",
        params={"address": "pair"},
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_history_pair_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_history_pair(
        address="pair",
        unix_time=1,
        block_number=2,
        step=60,
        skip_empty=True,
        direction="forward",
        count=10,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/liquidity/history/pair",
        params={
            "address": "pair",
            "unix_time": 1,
            "block_number": 2,
            "step": 60,
            "skip_empty": "true",
            "direction": "forward",
            "count": 10,
        },
        headers={"x-chain": "solana"},
    )


def test_defi_liquidity_latest_token_sends_addresses_as_json_list() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.liquidity_latest_token(addresses=["a", "b"])

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/liquidity/latest/token",
        json={"addresses": ["a", "b"]},
        headers={"x-chain": "solana"},
    )


def test_defi_solana_only_call_overrides_client_chain_for_that_request_only(
    mocker: MagicMock,
) -> None:
    sent: list[requests.PreparedRequest] = []

    def fake_adapter_send(
        request: requests.PreparedRequest, **kwargs: object
    ) -> requests.Response:
        sent.append(request)
        response = requests.Response()
        response.status_code = 200
        response._content = b'{"data": "ok"}'
        return response

    mocker.patch.object(HTTPAdapter, "send", side_effect=fake_adapter_send)
    http = RequestsClient(base_url="https://x/", headers={"x-chain": "ethereum"})
    client = DeFi(http=http)

    client.liquidity_ohlc_pair(address="pair")
    client.price(address="token")

    solana_only, multi_chain = sent
    assert solana_only.headers["x-chain"] == "solana"
    assert multi_chain.headers["x-chain"] == "ethereum"
    assert http.s.headers["x-chain"] == "ethereum"


def test_defi_trades_v3_sends_no_params_by_default() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_v3()

    mock_http.send.assert_called_once_with(path="defi/v3/txs", params={})


def test_defi_trades_v3_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_v3(
        offset=10,
        limit=20,
        sort_by="block_number",
        sort_type="desc",
        tx_type="add",
        source="raydium",
        owner="wallet",
        pool_id="pool",
        before_time=200,
        after_time=100,
        before_block_number=2000,
        after_block_number=1000,
        ui_amount_mode="raw",
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/txs",
        params={
            "offset": 10,
            "limit": 20,
            "sort_by": "block_number",
            "sort_type": "desc",
            "tx_type": "add",
            "source": "raydium",
            "owner": "wallet",
            "pool_id": "pool",
            "before_time": 200,
            "after_time": 100,
            "before_block_number": 2000,
            "after_block_number": 1000,
            "ui_amount_mode": "raw",
        },
    )


def test_defi_trades_token_v3_sends_only_address_by_default() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_token_v3(address="token")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/txs", params={"address": "token"}
    )


def test_defi_trades_token_v3_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_token_v3(
        address="token",
        offset=10,
        limit=20,
        sort_by="block_number",
        sort_type="desc",
        tx_type="buy",
        source="orca",
        owner="wallet",
        pool_id="pool",
        before_time=200,
        after_time=100,
        before_block_number=2000,
        after_block_number=1000,
        ui_amount_mode="raw",
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/txs",
        params={
            "address": "token",
            "offset": 10,
            "limit": 20,
            "sort_by": "block_number",
            "sort_type": "desc",
            "tx_type": "buy",
            "source": "orca",
            "owner": "wallet",
            "pool_id": "pool",
            "before_time": 200,
            "after_time": 100,
            "before_block_number": 2000,
            "after_block_number": 1000,
            "ui_amount_mode": "raw",
        },
    )


def test_defi_trades_recent_v3_sends_no_params_by_default() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_recent_v3()

    mock_http.send.assert_called_once_with(path="defi/v3/txs/recent", params={})


def test_defi_trades_recent_v3_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_recent_v3(
        offset=10,
        limit=500,
        tx_type="all",
        owner="wallet",
        before_time=200,
        after_time=100,
        before_block_number=2000,
        after_block_number=1000,
        ui_amount_mode="scaled",
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/txs/recent",
        params={
            "offset": 10,
            "limit": 500,
            "tx_type": "all",
            "owner": "wallet",
            "before_time": 200,
            "after_time": 100,
            "before_block_number": 2000,
            "after_block_number": 1000,
            "ui_amount_mode": "scaled",
        },
    )


def test_defi_trades_token_by_volume_v3_sends_required_params_on_solana() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_token_by_volume_v3(
        token_address="token", volume_type="usd", sort_type="desc"
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/txs-by-volume",
        params={"token_address": "token", "volume_type": "usd", "sort_type": "desc"},
        headers={"x-chain": "solana"},
    )


def test_defi_trades_token_by_volume_v3_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.trades_token_by_volume_v3(
        token_address="token",
        volume_type="amount",
        sort_type="asc",
        min_volume=1.5,
        max_volume=2500.25,
        sort_by="block_number",
        tx_type="sell",
        source="pump_amm",
        owner="wallet",
        before_time=200,
        after_time=100,
        ui_amount_mode="raw",
        offset=10,
        limit=500,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/txs-by-volume",
        params={
            "token_address": "token",
            "volume_type": "amount",
            "sort_type": "asc",
            "min_volume": 1.5,
            "max_volume": 2500.25,
            "sort_by": "block_number",
            "tx_type": "sell",
            "source": "pump_amm",
            "owner": "wallet",
            "before_time": 200,
            "after_time": 100,
            "ui_amount_mode": "raw",
            "offset": 10,
            "limit": 500,
        },
        headers={"x-chain": "solana"},
    )


def test_defi_mint_burn_txs_sends_tx_type_as_type_and_default_sort_by() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.mint_burn_txs(address="token", sort_type="desc", tx_type="mint")

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/mint-burn-txs",
        params={
            "address": "token",
            "sort_by": "block_time",
            "sort_type": "desc",
            "type": "mint",
        },
        headers={"x-chain": "solana"},
    )


def test_defi_mint_burn_txs_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.mint_burn_txs(
        address="token",
        sort_type="asc",
        tx_type="burn",
        sort_by="block_time",
        after_time=100,
        before_time=200,
        offset=10,
        limit=20,
    )

    mock_http.send.assert_called_once_with(
        path="defi/v3/token/mint-burn-txs",
        params={
            "address": "token",
            "sort_by": "block_time",
            "sort_type": "asc",
            "type": "burn",
            "after_time": 100,
            "before_time": 200,
            "offset": 10,
            "limit": 20,
        },
        headers={"x-chain": "solana"},
    )


def test_defi_latest_block_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = DeFi(http=mock_http)
    client.latest_block()

    mock_http.send.assert_called_once_with(path="defi/v3/txs/latest-block")
