from typing import Optional, cast

from birdeyepy.utils import BirdEyeApiUrls, BirdEyeRequestParams, IHttp


class Trader:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    def gainers_losers(
        self,
        *,
        time_frame: Optional[str] = "1W",
        sort_by: Optional[str] = "PnL",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 10,
    ) -> list:
        """The API provides detailed information top gainers/losers

        :param time_frame: The period to report on: ``yesterday``, ``today``, ``1W``,
                           ``30d`` or ``90d``. The client sends it as the API's
                           ``type`` query parameter.
        :param sort_by:    The field to rank by: ``PnL``, ``realized_pnl``,
                           ``unrealized_pnl`` or ``trader_score``.
        :param sort_type:  ``asc`` or ``desc``. Birdeye no longer documents this parameter,
                           so the server may ignore it.
        :param offset:     The number of results to skip.
        :param limit:      The number of results to return.
        """
        params = {
            "type": time_frame,
            "sort_by": sort_by,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
        }

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TRADER_GAINERS_LOSERS, **request)

        return cast(list, response)

    def seek_by_time(
        self,
        *,
        address: str,
        tx_type: Optional[str] = "swap",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 100,
        before_time: Optional[int] = 0,
        after_time: Optional[int] = 0,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get list of trades of a trader with time bound option.

        :param address:             The address of the trader.
        :param tx_type:             The type of transaction.
        :param offset:              The offset.
        :param limit:               The limit.
        :param before_time:         Specify the time seeked before using Unix timestamps in seconds
        :param after_time:          Specify the time seeked after using Unix timestamps in seconds
        :param ui_amount_mode:      Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {
            "address": address,
            "tx_type": tx_type,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
            "before_time": before_time,
            "after_time": after_time,
        }

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TRADER_SEEK_BY_TIME, **request)

        return cast(dict, response)
