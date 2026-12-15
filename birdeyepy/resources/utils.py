from typing import Optional, cast

from birdeyepy.utils import BirdEyeApiUrls, BirdEyeRequestParams, IHttp


class Utils:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    def credits(
        self, *, time_from: Optional[int] = None, time_to: Optional[int] = None
    ) -> dict:
        """Get the credit usage of the account that owns the API key.

        :param time_from:   Start time, as a Unix timestamp in seconds.
        :param time_to:     End time, as a Unix timestamp in seconds.
        """
        optional = {"time_from": time_from, "time_to": time_to}

        request: BirdEyeRequestParams = {
            "params": {k: v for k, v in optional.items() if v is not None}
        }
        response = self.http.send(path=BirdEyeApiUrls.UTILS_CREDITS, **request)

        return cast(dict, response)
