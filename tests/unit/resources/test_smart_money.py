# mypy: disable-error-code="attr-defined"
from unittest.mock import MagicMock

from birdeyepy.birdeye import BirdEye
from birdeyepy.resources.smart_money import SmartMoney


def test_client_has_smart_money_resource() -> None:
    assert isinstance(BirdEye(api_key="test").smart_money, SmartMoney)


def test_smart_money_token_list_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = SmartMoney(http=mock_http)
    client.token_list()

    mock_http.send.assert_called_once_with(path="smart-money/v1/token/list", params={})


def test_smart_money_token_list_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = SmartMoney(http=mock_http)
    client.token_list(
        interval="7d",
        trader_style="trenchers",
        sort_by="net_flow",
        sort_type="asc",
        offset=20,
        limit=10,
    )

    mock_http.send.assert_called_once_with(
        path="smart-money/v1/token/list",
        params={
            "interval": "7d",
            "trader_style": "trenchers",
            "sort_by": "net_flow",
            "sort_type": "asc",
            "offset": 20,
            "limit": 10,
        },
    )


def test_smart_money_money_flow_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = SmartMoney(http=mock_http)
    client.money_flow(token_address="token")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/token/money-flow",
        json={"token_address": "token"},
        headers={"x-chain": "solana"},
    )


def test_smart_money_money_flow_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = SmartMoney(http=mock_http)
    client.money_flow(
        token_address="token",
        wallet_tags=["kol", "whales"],
        frames=["5s", "15m", "1h"],
        wallets=["w1", "w2"],
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/token/money-flow",
        json={
            "token_address": "token",
            "wallet_tags": ["kol", "whales"],
            "frames": ["5s", "15m", "1h"],
            "wallets": ["w1", "w2"],
        },
        headers={"x-chain": "solana"},
    )


def test_smart_money_money_flow_splits_comma_separated_lists() -> None:
    mock_http = MagicMock()

    client = SmartMoney(http=mock_http)
    client.money_flow(
        token_address="token",
        wallet_tags="kol, whales,",
        frames="5s,1h",
        wallets="w1, w2",
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="defi/v3/token/money-flow",
        json={
            "token_address": "token",
            "wallet_tags": ["kol", "whales"],
            "frames": ["5s", "1h"],
            "wallets": ["w1", "w2"],
        },
        headers={"x-chain": "solana"},
    )
