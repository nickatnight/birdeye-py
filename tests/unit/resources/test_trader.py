import warnings
from typing import Any
from unittest.mock import MagicMock

import pytest

from birdeyepy.resources.trader import Trader
from birdeyepy.utils import BirdEyeApiUrls


def test_trader_gainers_losers_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Trader(http=mock_http)
    client.gainers_losers()

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TRADER_GAINERS_LOSERS,
        params={
            "type": "1W",
            "sort_by": "PnL",
            "sort_type": "desc",
            "offset": 0,
            "limit": 10,
        },
    )


def test_trader_gainers_losers_rejects_time_frame() -> None:
    mock_http = MagicMock()

    client = Trader(http=mock_http)
    removed_kwarg: dict[str, Any] = {"time_frame": "30d"}
    with pytest.raises(TypeError):
        client.gainers_losers(**removed_kwarg)

    mock_http.send.assert_not_called()


def test_trader_seek_by_time_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Trader(http=mock_http)
    client.seek_by_time(address="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TRADER_SEEK_BY_TIME,
        params={
            "address": "test",
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 100,
            "before_time": 0,
            "after_time": 0,
        },
    )


def test_trader_seek_by_time_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = Trader(http=mock_http)
    client.seek_by_time(address="test", ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TRADER_SEEK_BY_TIME,
        params={
            "address": "test",
            "tx_type": "swap",
            "sort_type": "desc",
            "offset": 0,
            "limit": 100,
            "before_time": 0,
            "after_time": 0,
            "ui_amount_mode": "raw",
        },
    )


def test_trader_gainers_losers_without_args_emits_no_warning() -> None:
    mock_http = MagicMock()

    client = Trader(http=mock_http)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        client.gainers_losers()

    assert mock_http.send.call_args.kwargs["params"]["type"] == "1W"


def test_trader_gainers_losers_sends_type_in_time_as_type() -> None:
    mock_http = MagicMock()

    client = Trader(http=mock_http)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        client.gainers_losers(type_in_time="today")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TRADER_GAINERS_LOSERS,
        params={
            "type": "today",
            "sort_by": "PnL",
            "sort_type": "desc",
            "offset": 0,
            "limit": 10,
        },
    )


def test_trader_gainers_losers_sends_empty_type_in_time_unchanged() -> None:
    mock_http = MagicMock()

    client = Trader(http=mock_http)
    client.gainers_losers(type_in_time="")

    assert mock_http.send.call_args.kwargs["params"]["type"] == ""


def test_trader_gainers_losers_sends_every_filter() -> None:
    mock_http = MagicMock()

    client = Trader(http=mock_http)
    client.gainers_losers(
        min_pnl=1000,
        max_pnl=5000.5,
        min_realized_pnl=1000,
        max_realized_pnl=2000,
        min_unrealized_pnl=1500,
        max_unrealized_pnl=2500,
        min_volume_usd=0,
        max_volume_usd=1e6,
        min_trade=0,
        max_trade=100,
    )

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.TRADER_GAINERS_LOSERS,
        params={
            "type": "1W",
            "sort_by": "PnL",
            "sort_type": "desc",
            "offset": 0,
            "limit": 10,
            "min_pnl": 1000,
            "max_pnl": 5000.5,
            "min_realized_pnl": 1000,
            "max_realized_pnl": 2000,
            "min_unrealized_pnl": 1500,
            "max_unrealized_pnl": 2500,
            "min_volume_usd": 0,
            "max_volume_usd": 1e6,
            "min_trade": 0,
            "max_trade": 100,
        },
    )
