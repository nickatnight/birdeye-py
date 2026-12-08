import warnings
from typing import Optional, cast

from birdeyepy.utils import BirdEyeApiUrls, BirdEyeRequestParams, IHttp


class Trader:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    def gainers_losers(
        self,
        *,
        type_in_time: Optional[str] = None,
        sort_by: Optional[str] = "PnL",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 10,
        min_pnl: Optional[float] = None,
        max_pnl: Optional[float] = None,
        min_realized_pnl: Optional[float] = None,
        max_realized_pnl: Optional[float] = None,
        min_unrealized_pnl: Optional[float] = None,
        max_unrealized_pnl: Optional[float] = None,
        min_volume_usd: Optional[float] = None,
        max_volume_usd: Optional[float] = None,
        min_trade: Optional[int] = None,
        max_trade: Optional[int] = None,
        time_frame: Optional[str] = None,
    ) -> list:
        """The API provides detailed information top gainers/losers

        :param type_in_time:        The period to report on: ``yesterday``, ``today``, ``1W``,
                                    ``30d`` or ``90d``. Defaults to ``1W``. The client sends
                                    it as the API's ``type`` query parameter.
        :param sort_by:             The field to rank by: ``PnL``, ``realized_pnl``,
                                    ``unrealized_pnl`` or ``trader_score``.
        :param sort_type:           ``asc`` or ``desc``. Birdeye no longer documents this parameter,
                                    so the server may ignore it.
        :param offset:              The number of results to skip.
        :param limit:               The number of results to return.
        :param min_pnl:             Minimum PnL in USD.
        :param max_pnl:             Maximum PnL in USD.
        :param min_realized_pnl:    Minimum realized PnL in USD.
        :param max_realized_pnl:    Maximum realized PnL in USD.
        :param min_unrealized_pnl:  Minimum unrealized PnL in USD.
        :param max_unrealized_pnl:  Maximum unrealized PnL in USD.
        :param min_volume_usd:      Minimum trading volume in USD.
        :param max_volume_usd:      Maximum trading volume in USD.
        :param min_trade:           Minimum number of trades.
        :param max_trade:           Maximum number of trades.
        :param time_frame:          Deprecated since 0.0.11, use ``type_in_time``. Still sent
                                    as ``type`` with a ``DeprecationWarning``; removed in 0.1.0.
                                    Passing both names raises ``TypeError``.
        """
        if time_frame is not None:
            if type_in_time is not None:
                raise TypeError("pass type_in_time or time_frame, not both")
            warnings.warn(
                "gainers_losers(time_frame=...) is deprecated, use type_in_time; "
                "time_frame will be removed in 0.1.0",
                DeprecationWarning,
                stacklevel=2,
            )
            type_in_time = time_frame

        params: dict[str, object] = {
            "type": type_in_time if type_in_time is not None else "1W",
            "sort_by": sort_by,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
        }
        optional = {
            "min_pnl": min_pnl,
            "max_pnl": max_pnl,
            "min_realized_pnl": min_realized_pnl,
            "max_realized_pnl": max_realized_pnl,
            "min_unrealized_pnl": min_unrealized_pnl,
            "max_unrealized_pnl": max_unrealized_pnl,
            "min_volume_usd": min_volume_usd,
            "max_volume_usd": max_volume_usd,
            "min_trade": min_trade,
            "max_trade": max_trade,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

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
