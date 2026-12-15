# mypy: disable-error-code="attr-defined"
from unittest.mock import MagicMock

from birdeyepy.birdeye import BirdEye
from birdeyepy.resources.market import Market


def test_client_has_market_resource() -> None:
    assert isinstance(BirdEye(api_key="test").market, Market)


def test_market_blockchain_metrics_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = Market(http=mock_http)
    client.blockchain_metrics()

    mock_http.send.assert_called_once_with(
        path="market/v1/blockchain-metrics",
        params={},
        headers={"x-chain": "solana"},
    )


def test_market_blockchain_metrics_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Market(http=mock_http)
    client.blockchain_metrics(
        time_frame="1D", time=1782864000, direction="forward", count=5
    )

    mock_http.send.assert_called_once_with(
        path="market/v1/blockchain-metrics",
        params={
            "time_frame": "1D",
            "time": 1782864000,
            "direction": "forward",
            "count": 5,
        },
        headers={"x-chain": "solana"},
    )


def test_market_protocol_coverage_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = Market(http=mock_http)
    client.protocol_coverage()

    mock_http.send.assert_called_once_with(
        path="market/v1/protocol-coverage", params={}
    )


def test_market_protocol_coverage_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Market(http=mock_http)
    client.protocol_coverage(protocol_type="dex", chains=["solana", "base"])

    mock_http.send.assert_called_once_with(
        path="market/v1/protocol-coverage",
        params={"type": "dex"},
        headers={"x-chains": "solana,base"},
    )


def test_market_protocol_coverage_sends_chains_string_as_given() -> None:
    mock_http = MagicMock()

    client = Market(http=mock_http)
    client.protocol_coverage(chains="solana,base")

    mock_http.send.assert_called_once_with(
        path="market/v1/protocol-coverage",
        params={},
        headers={"x-chains": "solana,base"},
    )


def test_market_stablecoin_list_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = Market(http=mock_http)
    client.stablecoin_list()

    mock_http.send.assert_called_once_with(
        path="market/v1/stablecoin/list",
        params={},
        headers={"x-chain": "solana"},
    )


def test_market_stablecoin_list_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Market(http=mock_http)
    client.stablecoin_list(min_circulating_supply=1000000.5)

    mock_http.send.assert_called_once_with(
        path="market/v1/stablecoin/list",
        params={"min_circulating_supply": 1000000.5},
        headers={"x-chain": "solana"},
    )
