from unittest.mock import MagicMock

import pytest
from requests.adapters import HTTPAdapter

from birdeyepy.utils.exceptions import BirdEyeRequestError
from birdeyepy.utils.http import (  # type: ignore
    RequestsClient,
    _get_headers,
    default_headers,
    requests,
)


def test_client_birdeye_request_error(mocker: MagicMock) -> None:
    # Arrange
    mocker.patch.object(
        requests.Session,
        "get",
        side_effect=requests.exceptions.HTTPError("Error"),
    )

    # Act
    client = RequestsClient()

    # Assert
    with pytest.raises(BirdEyeRequestError):
        client.send("fakeurl")


def test_get_headers(mocker: MagicMock) -> None:
    # Arrange
    headers = {"test": "test"}
    headers_response = {**headers, **default_headers}

    # Assert
    assert _get_headers(headers=headers) == headers_response


def test_client_birdeye_other_error(mocker: MagicMock) -> None:
    # Arrange
    mocker.patch.object(
        requests.Session,
        "get",
        side_effect=ValueError("Error"),
    )

    # Act
    client = RequestsClient()

    # Assert
    with pytest.raises(ValueError):
        client.send("fakeurl")


def test_client_success_response(mocker: MagicMock) -> None:
    # Arrange
    mock_response = MagicMock()
    mock_response.json = MagicMock(return_value={"data": "test"})
    mocker.patch.object(
        requests.Session,
        "get",
        return_value=mock_response,
    )

    # Act
    client = RequestsClient()
    response = client.send("fakeurl")

    # Assert
    assert response == {"data": "test"}
    mock_response.json.assert_called_once()
    mock_response.raise_for_status.assert_called_once()


def test_client_post_forwards_json_body_and_params(mocker: MagicMock) -> None:
    mock_post = mocker.patch.object(requests.Session, "post")

    client = RequestsClient()
    client.send("p", method="POST", json={"a": [1]}, params={"q": 1})

    mock_post.assert_called_once_with("p", json={"a": [1]}, params={"q": 1})


@pytest.fixture
def sent_requests(mocker: MagicMock) -> list[requests.PreparedRequest]:
    """Capture every request at the transport layer and answer 200 OK."""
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
    return sent


def test_client_per_call_headers_apply_to_that_request_only(
    sent_requests: list[requests.PreparedRequest],
) -> None:
    client = RequestsClient(
        base_url="https://x", headers={"x-chain": "solana", "X-API-KEY": "k"}
    )
    session_headers_before = dict(client.s.headers)

    client.send("/a", headers={"x-test": "1"})
    client.send("/b")

    first, second = sent_requests
    assert first.headers["x-test"] == "1"
    assert first.headers["Content-Type"] == "application/json"
    assert first.headers["X-API-KEY"] == "k"
    assert first.headers["x-chain"] == "solana"
    assert "x-test" not in second.headers
    assert dict(client.s.headers) == session_headers_before


def test_client_per_call_header_overrides_session_default_for_that_request_only(
    sent_requests: list[requests.PreparedRequest],
) -> None:
    client = RequestsClient(
        base_url="https://x", headers={"x-chain": "solana", "X-API-KEY": "k"}
    )
    session_headers_before = dict(client.s.headers)

    client.send("/a", headers={"x-chain": "ethereum"})
    client.send("/b")

    first, second = sent_requests
    assert first.headers["x-chain"] == "ethereum"
    assert second.headers["x-chain"] == "solana"
    assert client.s.headers["x-chain"] == "solana"
    assert dict(client.s.headers) == session_headers_before
