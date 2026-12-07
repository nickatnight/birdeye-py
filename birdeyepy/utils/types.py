from typing import NotRequired, TypedDict


class BirdEyeRequestParams(TypedDict):
    params: NotRequired[dict]
    headers: NotRequired[dict]
    json: NotRequired[dict]
