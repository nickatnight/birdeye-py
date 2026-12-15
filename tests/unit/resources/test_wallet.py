from unittest.mock import MagicMock

from birdeyepy.resources.wallet import Wallet
from birdeyepy.utils import BirdEyeApiUrls


def test_wallet_supported_networks_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Wallet(http=mock_http)
    client.supported_networks()

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_SUPPORTED_NETWORKS
    )


def test_wallet_portfolio_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Wallet(http=mock_http)
    client.portfolio(wallet="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_PORTFOLIO,
        params={"wallet": "test"},
        headers={"x-chain": "solana"},
    )


def test_wallet_portfolio_multichain_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Wallet(http=mock_http)
    client.portfolio_multichain(wallet="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_PORTFOLIO_MULTICHAIN,
        params={"wallet": "test"},
    )


def test_wallet_token_balance_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Wallet(http=mock_http)
    client.token_balance(wallet="w", token_address="t")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_TOKEN_BALANCE,
        params={"wallet": "w", "token_address": "t"},
    )


def test_wallet_transaction_history_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Wallet(http=mock_http)
    client.transaction_history(wallet="test", before="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_TRANSACTION_HISTORY,
        params={"wallet": "test", "before": "test", "limit": 100},
        headers={"x-chain": "solana"},
    )


def test_wallet_transaction_history_multichain_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Wallet(http=mock_http)
    client.transaction_history_multichain(wallet="test")

    # Assert
    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_TRANSACTION_HISTORY_MULTICHAIN,
        params={"wallet": "test"},
    )


def test_wallet_transaction_simulation_api_called_with_expected_args() -> None:
    # Arrange
    mock_http = MagicMock()

    # Act
    client = Wallet(http=mock_http)
    client.transaction_simulation(
        from_address="test", to_address="test", value="test", data="test"
    )

    # Assert
    mock_http.send.assert_called_once_with(
        method="POST",
        path=BirdEyeApiUrls.WALLET_TRANSACTION_SIMULATION,
        params={"from": "test", "to": "test", "value": "test", "data": "test"},
    )


def test_wallet_portfolio_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.portfolio(wallet="test", ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_PORTFOLIO,
        params={"wallet": "test", "ui_amount_mode": "raw"},
        headers={"x-chain": "solana"},
    )


def test_wallet_token_balance_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.token_balance(wallet="w", token_address="t", ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_TOKEN_BALANCE,
        params={"wallet": "w", "token_address": "t", "ui_amount_mode": "raw"},
    )


def test_wallet_transaction_history_sends_ui_amount_mode() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.transaction_history(wallet="test", ui_amount_mode="raw")

    mock_http.send.assert_called_once_with(
        path=BirdEyeApiUrls.WALLET_TRANSACTION_HISTORY,
        params={"wallet": "test", "limit": 100, "ui_amount_mode": "raw"},
        headers={"x-chain": "solana"},
    )


def test_wallet_current_net_worth_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.current_net_worth(wallet="w", sort_type="desc")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/current-net-worth",
        params={"wallet": "w", "sort_type": "desc"},
    )


def test_wallet_current_net_worth_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.current_net_worth(
        wallet="w",
        sort_type="asc",
        filter_value=1.5,
        sort_by="value",
        flags=["include_low_liquidity", "x"],
        limit=50,
        offset=100,
    )

    mock_http.send.assert_called_once_with(
        path="wallet/v2/current-net-worth",
        params={
            "wallet": "w",
            "sort_type": "asc",
            "filter_value": 1.5,
            "sort_by": "value",
            "flags": "include_low_liquidity,x",
            "limit": 50,
            "offset": 100,
        },
    )


def test_wallet_net_worth_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.net_worth(wallet="w", sort_type="desc")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/net-worth",
        params={"wallet": "w", "sort_type": "desc"},
        headers={"x-chain": "solana"},
    )


def test_wallet_net_worth_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.net_worth(
        wallet="w",
        sort_type="asc",
        includes=["include_low_liquidity", "x"],
        count=30,
        direction="forward",
        time="2025-07-30 02:00:00",
        type_in_time="1h",
    )

    mock_http.send.assert_called_once_with(
        path="wallet/v2/net-worth",
        params={
            "wallet": "w",
            "sort_type": "asc",
            "includes": "include_low_liquidity,x",
            "count": 30,
            "direction": "forward",
            "time": "2025-07-30 02:00:00",
            "type": "1h",
        },
        headers={"x-chain": "solana"},
    )


def test_wallet_net_worth_details_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.net_worth_details(wallet="w", sort_type="desc")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/net-worth-details",
        params={"wallet": "w", "sort_type": "desc"},
        headers={"x-chain": "solana"},
    )


def test_wallet_net_worth_details_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.net_worth_details(
        wallet="w",
        sort_type="asc",
        time="2025-07-30 02:00:00",
        includes=["include_low_liquidity", "x"],
        type_in_time="4h",
        limit=50,
        offset=100,
    )

    mock_http.send.assert_called_once_with(
        path="wallet/v2/net-worth-details",
        params={
            "wallet": "w",
            "sort_type": "asc",
            "time": "2025-07-30 02:00:00",
            "includes": "include_low_liquidity,x",
            "type": "4h",
            "limit": 50,
            "offset": 100,
        },
        headers={"x-chain": "solana"},
    )


def test_wallet_net_worth_summary_multiple_sends_wallet_list_as_given() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.net_worth_summary_multiple(wallets=["w1", "w2"])

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/net-worth-summary/multiple",
        json={"wallets": ["w1", "w2"]},
        headers={"x-chain": "solana"},
    )


def test_wallet_net_worth_summary_multiple_splits_comma_separated_wallets() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.net_worth_summary_multiple(wallets="w1, w2,")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/net-worth-summary/multiple",
        json={"wallets": ["w1", "w2"]},
        headers={"x-chain": "solana"},
    )


def test_wallet_first_funded_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.first_funded(wallets=["w1", "w2"])

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/tx/first-funded",
        json={"wallets": ["w1", "w2"]},
        headers={"x-chain": "solana"},
    )


def test_wallet_first_funded_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.first_funded(wallets=["w1"], token_address="tok")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/tx/first-funded",
        json={"wallets": ["w1"], "token_address": "tok"},
        headers={"x-chain": "solana"},
    )


def test_wallet_first_funded_splits_comma_separated_wallets() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.first_funded(wallets="w1, w2,")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/tx/first-funded",
        json={"wallets": ["w1", "w2"]},
        headers={"x-chain": "solana"},
    )


def test_wallet_funded_by_sends_wallet() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.funded_by(wallet="w")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/funded-by",
        params={"wallet": "w"},
        headers={"x-chain": "solana"},
    )


def test_wallet_leaderboard_sends_no_params_by_default() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.leaderboard()

    mock_http.send.assert_called_once_with(
        path="wallet/v2/leaderboard",
        params={},
        headers={"x-chain": "solana"},
    )


def test_wallet_leaderboard_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.leaderboard(
        from_value=200000.0,
        to_value=500000.0,
        sort_by="realized_pnl",
        interval="30d",
        pnl_method="wac",
        min_trade=1,
        max_trade=1000,
        min_volume_usd=10.0,
        max_volume_usd=1e6,
        min_realized_pnl=-5.0,
        max_realized_pnl=5e5,
        min_unrealized_pnl=-6.0,
        max_unrealized_pnl=6e5,
        limit=50,
        offset=100,
    )

    mock_http.send.assert_called_once_with(
        path="wallet/v2/leaderboard",
        params={
            "from_value": 200000.0,
            "to_value": 500000.0,
            "sort_by": "realized_pnl",
            "interval": "30d",
            "pnl_method": "wac",
            "min_trade": 1,
            "max_trade": 1000,
            "min_volume_usd": 10.0,
            "max_volume_usd": 1e6,
            "min_realized_pnl": -5.0,
            "max_realized_pnl": 5e5,
            "min_unrealized_pnl": -6.0,
            "max_unrealized_pnl": 6e5,
            "limit": 50,
            "offset": 100,
        },
        headers={"x-chain": "solana"},
    )


def test_wallet_pnl_multiple_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_multiple(token_address="tok", wallets=["w1", "w2"])

    mock_http.send.assert_called_once_with(
        path="wallet/v2/pnl/multiple",
        params={"token_address": "tok", "wallets": "w1,w2"},
    )


def test_wallet_pnl_multiple_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_multiple(token_address="tok", wallets="w1,w2", pnl_method="wac")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/pnl/multiple",
        params={"token_address": "tok", "wallets": "w1,w2", "pnl_method": "wac"},
    )


def test_wallet_pnl_chart_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_chart(wallet="w")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/pnl/chart",
        params={"wallet": "w"},
    )


def test_wallet_pnl_chart_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_chart(
        wallet="w",
        position_scope="cumulative",
        time_from="2026-09-01 00:00:00",
        time_to="2026-12-01 00:00:00",
        pnl_method="wac",
    )

    mock_http.send.assert_called_once_with(
        path="wallet/v2/pnl/chart",
        params={
            "wallet": "w",
            "position_scope": "cumulative",
            "time_from": "2026-09-01 00:00:00",
            "time_to": "2026-12-01 00:00:00",
            "pnl_method": "wac",
        },
    )


def test_wallet_pnl_summary_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_summary(wallet="w")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/pnl/summary",
        params={"wallet": "w"},
    )


def test_wallet_pnl_summary_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_summary(
        wallet="w", duration="7d", position_scope="cumulative", pnl_method="wac"
    )

    mock_http.send.assert_called_once_with(
        path="wallet/v2/pnl/summary",
        params={
            "wallet": "w",
            "duration": "7d",
            "position_scope": "cumulative",
            "pnl_method": "wac",
        },
    )


def test_wallet_pnl_details_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_details(wallet="w")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/pnl/details",
        json={"wallet": "w"},
    )


def test_wallet_pnl_details_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_details(
        wallet="w",
        token_addresses=["t1", "t2"],
        duration="30d",
        position_scope="cumulative",
        pnl_method="wac",
        sort_type="asc",
        sort_by="last_trade",
        limit=50,
        offset=100,
    )

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/pnl/details",
        json={
            "wallet": "w",
            "token_addresses": ["t1", "t2"],
            "duration": "30d",
            "position_scope": "cumulative",
            "pnl_method": "wac",
            "sort_type": "asc",
            "sort_by": "last_trade",
            "limit": 50,
            "offset": 100,
        },
    )


def test_wallet_pnl_details_splits_comma_separated_token_addresses() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.pnl_details(wallet="w", token_addresses="t1, t2,")

    assert mock_http.send.call_args.kwargs["json"]["token_addresses"] == ["t1", "t2"]


def test_wallet_balance_change_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.balance_change(address="w")

    mock_http.send.assert_called_once_with(
        path="wallet/v2/balance-change",
        params={"address": "w"},
    )


def test_wallet_balance_change_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.balance_change(
        address="w",
        token_address="tok",
        time_from=1_700_000_000,
        time_to=1_700_086_400,
        token_type="SPL",
        change_type="increase",
        offset=100,
        limit=50,
        ui_amount_mode="raw",
    )

    mock_http.send.assert_called_once_with(
        path="wallet/v2/balance-change",
        params={
            "address": "w",
            "token_address": "tok",
            "time_from": 1_700_000_000,
            "time_to": 1_700_086_400,
            "type": "SPL",
            "change_type": "increase",
            "offset": 100,
            "limit": 50,
            "ui_amount_mode": "raw",
        },
    )


def test_wallet_token_balance_multiple_sends_token_list_as_given() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.token_balance_multiple(wallet="w", token_addresses=["t1", "t2"])

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/token-balance",
        json={"wallet": "w", "token_addresses": ["t1", "t2"]},
    )


def test_wallet_token_balance_multiple_splits_comma_separated_token_addresses() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.token_balance_multiple(wallet="w", token_addresses="t1, t2,")

    assert mock_http.send.call_args.kwargs["json"]["token_addresses"] == ["t1", "t2"]


def test_wallet_transfer_list_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.transfer_list(wallet="w")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/transfer",
        json={"wallet": "w"},
    )


def test_wallet_transfer_list_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.transfer_list(
        wallet="w",
        token_address="tok",
        flow="in",
        token_id="42",
        action="mint",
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
        path="wallet/v2/transfer",
        json={
            "wallet": "w",
            "token_address": "tok",
            "flow": "in",
            "token_id": "42",
            "action": "mint",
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


def test_wallet_transfer_total_sends_required_params_only() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.transfer_total(wallet="w")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="wallet/v2/transfer/total",
        json={"wallet": "w"},
    )


def test_wallet_transfer_total_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Wallet(http=mock_http)
    client.transfer_total(
        wallet="w",
        token_address="tok",
        flow="out",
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
        path="wallet/v2/transfer/total",
        json={
            "wallet": "w",
            "token_address": "tok",
            "flow": "out",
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
