from typing import Optional, cast

from birdeyepy.utils import BirdEyeApiUrls, BirdEyeRequestParams, IHttp, as_api_args


class Pair:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    @as_api_args
    def overview_multiple(
        self,
        *,
        list_address: list[str],
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get overview of multiple pairs.

        :param list_address:        A list of addresses
        :param ui_amount_mode:      Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params: dict[str, str | list[str]] = {"list_address": list_address}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.PAIR_OVERVIEW_MULTIPLE, **request)

        return cast(dict, response)

    @as_api_args
    def overview_single(
        self,
        *,
        address: str,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get overview of single pair

        :param list_address:        A list of addresses
        :param ui_amount_mode:      Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {"address": address}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.PAIR_OVERVIEW_SINGLE, **request)

        return cast(dict, response)
