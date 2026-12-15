# mypy: disable-error-code="attr-defined"
from unittest.mock import MagicMock

from birdeyepy.birdeye import BirdEye
from birdeyepy.resources.identity import Identity


def test_client_has_identity_resource() -> None:
    assert isinstance(BirdEye(api_key="test").identity, Identity)


def test_identity_single_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = Identity(http=mock_http)
    client.single(address="toly.sol")

    mock_http.send.assert_called_once_with(
        path="identity/v1/single", params={"address": "toly.sol"}
    )


def test_identity_multiple_sends_addresses_as_json_list() -> None:
    mock_http = MagicMock()

    client = Identity(http=mock_http)
    client.multiple(addresses=["a1", "toly.sol"])

    mock_http.send.assert_called_once_with(
        method="POST",
        path="identity/v1/multiple",
        json={"addresses": ["a1", "toly.sol"]},
    )


def test_identity_multiple_splits_comma_separated_addresses() -> None:
    mock_http = MagicMock()

    client = Identity(http=mock_http)
    client.multiple(addresses="a1, a2,")

    mock_http.send.assert_called_once_with(
        method="POST",
        path="identity/v1/multiple",
        json={"addresses": ["a1", "a2"]},
    )


def test_identity_domains_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = Identity(http=mock_http)
    client.domains(address="wallet")

    mock_http.send.assert_called_once_with(
        path="identity/v1/domains", params={"address": "wallet"}
    )


def test_identity_domains_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Identity(http=mock_http)
    client.domains(address="wallet", offset=50, limit=100)

    mock_http.send.assert_called_once_with(
        path="identity/v1/domains",
        params={"address": "wallet", "offset": 50, "limit": 100},
    )
