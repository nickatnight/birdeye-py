# mypy: disable-error-code="attr-defined"
from unittest.mock import MagicMock

from birdeyepy.birdeye import BirdEye
from birdeyepy.resources.utils import Utils


def test_client_has_utils_resource() -> None:
    assert isinstance(BirdEye(api_key="test").utils, Utils)


def test_utils_credits_called_with_expected_args() -> None:
    mock_http = MagicMock()

    client = Utils(http=mock_http)
    client.credits()

    mock_http.send.assert_called_once_with(path="utils/v1/credits", params={})


def test_utils_credits_sends_every_optional_param() -> None:
    mock_http = MagicMock()

    client = Utils(http=mock_http)
    client.credits(time_from=1782864000, time_to=1785369600)

    mock_http.send.assert_called_once_with(
        path="utils/v1/credits",
        params={"time_from": 1782864000, "time_to": 1785369600},
    )
