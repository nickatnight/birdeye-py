from typing import Optional, cast

from birdeyepy.utils import (
    BirdEyeApiUrls,
    BirdEyeRequestParams,
    IHttp,
    as_api_args,
    temp_remove_x_chain_header,
)


class Search:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    @as_api_args
    @temp_remove_x_chain_header
    def token_market_data(
        self,
        *,
        keyword: str,
        markets: list[str] | str,
        sort_by: Optional[str] = "volume_24h_usd",
        sort_type: Optional[str] = "desc",
        verify_token: Optional[bool] = None,
        chain: Optional[str] = "all",
        offset: Optional[int] = 0,
        limit: Optional[int] = 20,
        target: Optional[str] = None,
        search_mode: Optional[str] = None,
        search_by: Optional[str] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Search for token and market data by matching a pattern or a specific token, market address.

        :param list_address:        A list of addresses
        :param target:              ``all``, ``token`` or ``market``. The server default applies when omitted.
        :param search_mode:         ``exact`` or ``fuzzy``. The server default applies when omitted.
        :param search_by:           ``combination``, ``address``, ``name`` or ``symbol``. The server default applies when omitted.
        :param ui_amount_mode:      Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {
            "offset": offset,
            "limit": limit,
            "chain": chain,
            "keyword": keyword,
            "sort_by": sort_by,
            "sort_type": sort_type,
            "verify_token": verify_token,
            "markets": markets,
        }

        if verify_token is not None:
            params["verify_token"] = verify_token

        optional = {
            "target": target,
            "search_mode": search_mode,
            "search_by": search_by,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.SEARCH_TOKEN_MARKET_DATA, **request
        )

        return cast(dict, response)
