from birdeyepy.utils.helpers import as_api_args, as_json_list


def test_as_api_args_with_list() -> None:
    # Arrange
    @as_api_args
    def uat_function(ids: str | list) -> None:
        assert ids == "a,b,c"

    # Assert
    uat_function(ids=["a", "b", "c"])


def test_as_json_list_passes_a_list_through() -> None:
    assert as_json_list(["w1", "w2"]) == ["w1", "w2"]


def test_as_json_list_splits_a_comma_separated_string() -> None:
    assert as_json_list("w1, w2,") == ["w1", "w2"]
