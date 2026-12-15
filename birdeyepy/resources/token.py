from collections.abc import Sequence
from typing import Optional, cast

from birdeyepy.utils import (
    BirdEyeApiUrls,
    BirdEyeChainEnum,
    BirdEyeRequestParams,
    IHttp,
    as_api_args,
    as_json_list,
)


def _reject_non_range_kwargs(method: str, filters: dict[str, Optional[float]]) -> None:
    unknown = [k for k in filters if not k.startswith(("min_", "max_"))]
    if unknown:
        raise TypeError(f"{method}() got unexpected keyword arguments: {unknown}")


class Token:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    def list_all(
        self,
        *,
        sort_by: Optional[str] = "v24hUSD",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 50,
        min_liquidity: Optional[int] = 50,
        max_liquidity: Optional[float] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get token list of any supported chains.

        :param sort_by:         The field to sort by.
        :param sort_type:       The type of sorting.
        :param offset:          The offset
        :param limit:           The limit
        :param min_liquidity:   The minimum liquidity to check.
        :param max_liquidity:   Only tokens with liquidity below this value.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params: dict[str, object] = {
            "sort_by": sort_by,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
            "min_liquidity": min_liquidity,
        }
        optional = {"max_liquidity": max_liquidity, "ui_amount_mode": ui_amount_mode}
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_TOKEN_LIST, **request)

        return cast(dict, response)

    @as_api_args
    def security(self, address: str, *, include: Optional[list[str]] = None) -> dict:
        """Get token security of any supported chains.

        :param address:     The address of the token.
        :param include:     Extra security components (Solana only): ``holder``, ``market``,
                            ``liquidity``, ``risk_score_history``, ``top_holder_list``.
        """
        params: dict[str, object] = {"address": address}

        if include is not None:
            params["include"] = include

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_SECURITY, **request)

        return cast(dict, response)

    @as_api_args
    def overview(
        self,
        address: str,
        *,
        frames: Optional[str | list[str]] = None,
        includes: Optional[str | list[str]] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get overview of a token.

        :param address:         The address of the token.
        :param frames:          Up to 8 custom time intervals, e.g. ``1m``, ``90m``, ``1440m``. A list or a comma-separated string.
        :param includes:        Extra data to include: ``money_flow`` (Solana only). A list or a comma-separated string.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params: dict[str, object] = {"address": address}
        optional = {
            "frames": frames,
            "includes": includes,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_OVERVIEW, **request)

        return cast(dict, response)

    def creation_info(self, address: str) -> dict:
        """Get creation info of a token.

        :param address:     The address of the token.
        """
        params = {"address": address}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_CREATION_INFO, **request)

        return cast(dict, response)

    @as_api_args
    def trending(
        self,
        sort_by: str = "rank",
        sort_type: str = "asc",
        offset: int = 0,
        limit: int = 10,
        *,
        mode: Optional[str] = None,
        interval: Optional[str] = None,
        includes: Optional[list[str]] = None,
        frames: Optional[list[str]] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Retrieve a dynamic and up-to-date list of trending tokens based on specified sorting criteria.

        :param sort_by:         The field to sort by.
        :param sort_type:       The type of sorting.
        :param offset:          The offset.
        :param limit:           The limit.
        :param mode:            ``classic`` or ``selective``. The server default applies when omitted.
        :param interval:        ``5m``, ``30m``, ``1h``, ``4h`` or ``24h``. ``5m`` and ``30m`` need
                                ``mode="selective"``. The server default applies when omitted.
        :param includes:        Solana enrichment groups: ``holder_stats``, ``trade_data``.
        :param frames:          Extra trade-data intervals (``5m``, ``30m``, ``1h``, ``4h``, ``24h``).
                                Needs ``includes=["trade_data"]``.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {
            "sort_by": sort_by,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
        }
        optional = {
            "mode": mode,
            "interval": interval,
            "includes": includes,
            "frames": frames,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_TRENDING, **request)

        return cast(dict, response)

    def list_all_v2(self) -> dict:
        """This endpoint facilitates the retrieval of a list of tokens on a specified blockchain network. This upgraded version is exclusive to business and enterprise packages. By simply including the header for the requested blockchain without any query parameters, business and enterprise users can get the full list of tokens on the specified blockchain in the URL returned in the response. This removes the need for the limit response of the previous version and reduces the workload of making multiple calls.

        .. note::
            Birdeye no longer documents this endpoint, so it may stop working.
        """
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_LIST_V2, method="POST")

        return cast(dict, response)

    @as_api_args
    def new_listing(
        self,
        time_to: int,
        limit: Optional[int] = None,
        meme_platform_enabled: Optional[bool] = None,
    ) -> dict:
        """Get newly listed tokens of any supported chains.

        :param time_to:                 Specify the end time using Unix timestamps in seconds
        :param limit:                   The limit
        :param meme_platform_enabled:   Enable to receive token new listing from meme platforms (eg: pump.fun). This filter only supports Solana
        """
        params = {
            "time_to": time_to,
        }

        if limit is not None:
            params["limit"] = limit

        if meme_platform_enabled is not None:
            params["meme_platform_enabled"] = meme_platform_enabled

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_NEW_LISTING, **request)

        return cast(dict, response)

    @as_api_args
    def top_traders(
        self,
        address: str,
        time_frame: Optional[str] = "24h",
        sort_type: Optional[str] = "desc",
        sort_by: Optional[str] = "volume",
        offset: Optional[int] = 0,
        limit: Optional[int] = 10,
        *,
        ui_amount_mode: Optional[str] = None,
        wallet_tags: Optional[list[str]] = None,
        get_holders_networth: Optional[bool] = None,
        min_volume: Optional[float] = None,
        max_volume: Optional[float] = None,
        min_volume_usd: Optional[float] = None,
        max_volume_usd: Optional[float] = None,
        min_trade: Optional[float] = None,
        max_trade: Optional[float] = None,
        min_realized_pnl: Optional[float] = None,
        max_realized_pnl: Optional[float] = None,
        min_unrealized_pnl: Optional[float] = None,
        max_unrealized_pnl: Optional[float] = None,
    ) -> dict:
        """Get top traders of given token.

        The ``min_*``/``max_*`` filters are inclusive bounds and are not supported
        when ``sort_by="hold_volume"``.

        :param address:                 The address of the token.
        :param time_frame:              The time frame for the data (e.g., '24h', '7d').
        :param sort_type:               The type of sorting.
        :param sort_by:                 The field to sort by.
        :param offset:                  The offset.
        :param limit:                   The limit.
        :param ui_amount_mode:          Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        :param wallet_tags:             Solana wallet tags to filter by: ``dev``, ``bundler``,
                                        ``sniper``, ``insider``, ``smart_trader``.
        :param get_holders_networth:    Solana only. Include net worth, SOL balance and funding
                                        for each trader.
        :param min_volume:              Minimum token volume.
        :param max_volume:              Maximum token volume.
        :param min_volume_usd:          Minimum USD volume.
        :param max_volume_usd:          Maximum USD volume.
        :param min_trade:               Minimum trade count.
        :param max_trade:               Maximum trade count.
        :param min_realized_pnl:        Minimum realized PnL.
        :param max_realized_pnl:        Maximum realized PnL.
        :param min_unrealized_pnl:      Minimum unrealized PnL.
        :param max_unrealized_pnl:      Maximum unrealized PnL.
        """
        params: dict[str, object] = {
            "address": address,
            "time_frame": time_frame,
            "sort_type": sort_type,
            "sort_by": sort_by,
            "offset": offset,
            "limit": limit,
        }
        optional = {
            "ui_amount_mode": ui_amount_mode,
            "wallet_tags": wallet_tags,
            "get_holders_networth": get_holders_networth,
            "min_volume": min_volume,
            "max_volume": max_volume,
            "min_volume_usd": min_volume_usd,
            "max_volume_usd": max_volume_usd,
            "min_trade": min_trade,
            "max_trade": max_trade,
            "min_realized_pnl": min_realized_pnl,
            "max_realized_pnl": max_realized_pnl,
            "min_unrealized_pnl": min_unrealized_pnl,
            "max_unrealized_pnl": max_unrealized_pnl,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_TOP_TRADERS, **request)

        return cast(dict, response)

    def all_markets(
        self,
        address: str,
        time_frame: Optional[str] = "24h",
        sort_type: Optional[str] = "desc",
        sort_by: Optional[str] = "liquidity",
        offset: Optional[int] = 0,
        limit: Optional[int] = 10,
    ) -> dict:
        """The API provides detailed information about the markets for a specific cryptocurrency token on a specified blockchain. Users can retrieve data for one or multiple markets related to a single token. This endpoint requires the specification of a token address and the blockchain to filter results. Additionally, it supports optional query parameters such as offset, limit, and required sorting by liquidity or sort type (ascending or descending) to refine the output.

        :param address:     The address of the token.
        :param time_frame:  The time frame for the data (e.g., '24h', '7d').
        :param sort_type:   The type of sorting.
        :param sort_by:     The field to sort by.
        :param offset:      The offset.
        :param limit:       The limit.
        """
        params = {
            "address": address,
            "time_frame": time_frame,
            "sort_type": sort_type,
            "sort_by": sort_by,
            "offset": offset,
            "limit": limit,
        }

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_ALL_MARKETS, **request)

        return cast(dict, response)

    def market_metadata_single(self, address: str) -> dict:
        """Get metadata of single token

        :param address:       The address of the token.
        """
        params = {"address": address}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_METADATA_SINGLE, **request)

        return cast(dict, response)

    @as_api_args
    def market_metadata_multiple(self, addresses: str | list[str]) -> dict:
        """Get metadata of multiple tokens

        :param addresses:       The address of the token...can be comma separated string or list of strings.
        """
        params = {"list_address": addresses}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_METADATA_MULTIPLE, **request
        )

        return cast(dict, response)

    def market_data(
        self, address: str, *, ui_amount_mode: Optional[str] = None
    ) -> dict:
        """Get market data of single token.

        :param address:         The address of the token.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {"address": address}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_MARKET_DATA, **request)

        return cast(dict, response)

    @as_api_args
    def trade_data_single(
        self,
        address: str,
        *,
        frames: Optional[str | list[str]] = None,
        includes: Optional[str | list[str]] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get trade data of single token

        :param addresses:       The address of the token.
        :param frames:          Up to 8 custom time intervals, e.g. ``1m``, ``90m``, ``1440m``. A list or a comma-separated string.
        :param includes:        Extra data to include: ``money_flow`` (Solana only). A list or a comma-separated string.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params: dict[str, object] = {"address": address}
        optional = {
            "frames": frames,
            "includes": includes,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_TRADE_DATA_SINGLE, **request
        )

        return cast(dict, response)

    @as_api_args
    def trade_data_multiple(
        self,
        addresses: str | list[str],
        *,
        frames: Optional[str | list[str]] = None,
        includes: Optional[str | list[str]] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get trade data of multiple tokens.

        :param addresses:       The address of the token...can be comma separated string or list of strings.
        :param frames:          Up to 8 custom time intervals, e.g. ``1m``, ``90m``, ``1440m``. A list or a comma-separated string.
        :param includes:        Extra data to include: ``money_flow`` (Solana only). A list or a comma-separated string.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params: dict[str, object] = {"list_address": addresses}
        optional = {
            "frames": frames,
            "includes": includes,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_TRADE_DATA_MULTIPLE, **request
        )

        return cast(dict, response)

    @as_api_args
    def holder(
        self,
        address: str,
        offset: int = 0,
        limit: int = 100,
        *,
        token_id: Optional[str] = None,
        mode: Optional[str] = None,
        get_holder_infos: Optional[bool] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get top holder list of the given token.

        :param address:             The address of the token.
        :param offset:              The offset.
        :param limit:               The limit.
        :param token_id:            Robinhood only. Token ID within a multi-token contract,
                                    as a decimal string.
        :param mode:                Solana only. ``token_account`` or ``wallet``. The server
                                    default applies when omitted.
        :param get_holder_infos:    Solana only, needs ``mode="wallet"``. Include net worth,
                                    SOL balance and funding for each holder.
        :param ui_amount_mode:      Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params: dict[str, object] = {
            "address": address,
            "offset": offset,
            "limit": limit,
        }
        optional = {
            "token_id": token_id,
            "mode": mode,
            "get_holder_infos": get_holder_infos,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_HOLDER, **request)

        return cast(dict, response)

    @as_api_args
    def price_stats_single(
        self,
        *,
        address: str,
        list_timeframe: Optional[str | list[str]] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get price statistics of a token over one or more time frames.

        :param address:         The address of the token.
        :param list_timeframe:  ``1m``, ``5m``, ``30m``, ``1h``, ``2h``, ``4h``, ``8h``, ``24h``, ``2d``, ``3d`` or ``7d``. A list or a comma-separated string.
        :param ui_amount_mode:  Solana only. ``raw``, ``scaled`` or ``both`` amounts for scaled UI amount tokens. The server default applies when omitted.
        """
        params: dict[str, object] = {"address": address}
        optional = {"list_timeframe": list_timeframe, "ui_amount_mode": ui_amount_mode}
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_PRICE_STATS_SINGLE, **request
        )

        return cast(dict, response)

    @as_api_args
    def price_stats_multiple(
        self,
        *,
        addresses: str | list[str],
        list_timeframe: Optional[str | list[str]] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get price statistics of multiple tokens over one or more time frames.

        :param addresses:       The addresses of the tokens, as a list or a comma-separated string.
        :param list_timeframe:  ``1m``, ``5m``, ``30m``, ``1h``, ``2h``, ``4h``, ``8h``, ``24h``, ``2d``, ``3d`` or ``7d``. A list or a comma-separated string.
        :param ui_amount_mode:  Solana only. ``raw``, ``scaled`` or ``both`` amounts for scaled UI amount tokens. The server default applies when omitted.
        """
        optional = {"list_timeframe": list_timeframe, "ui_amount_mode": ui_amount_mode}
        params = {k: v for k, v in optional.items() if v is not None}

        request: BirdEyeRequestParams = {
            "json": {"list_address": addresses},
            "params": params,
        }
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.TOKEN_PRICE_STATS_MULTIPLE, **request
        )

        return cast(dict, response)

    @as_api_args
    def market_data_multiple(
        self, *, addresses: str | list[str], ui_amount_mode: Optional[str] = None
    ) -> dict:
        """Get market data of multiple tokens.

        :param addresses:       The addresses of the tokens, as a list or a comma-separated string.
        :param ui_amount_mode:  Solana only. ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default applies when omitted.
        """
        params = {"list_address": addresses}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_MARKET_DATA_MULTIPLE, **request
        )

        return cast(dict, response)

    def exit_liquidity(self, *, address: str) -> dict:
        """Base only. Get the exit liquidity of a token.

        Always sends ``x-chain: base``, whatever chain the client was built with.

        :param address:     The address of the token.
        """
        request: BirdEyeRequestParams = {
            "params": {"address": address},
            "headers": {"x-chain": BirdEyeChainEnum.BASE},
        }
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_EXIT_LIQUIDITY, **request)

        return cast(dict, response)

    @as_api_args
    def exit_liquidity_multiple(self, *, addresses: str | list[str]) -> dict:
        """Base only. Get the exit liquidity of multiple tokens.

        Always sends ``x-chain: base``, whatever chain the client was built with.

        :param addresses:   The addresses of the tokens, as a list or a comma-separated string.
        """
        request: BirdEyeRequestParams = {
            "params": {"list_address": addresses},
            "headers": {"x-chain": BirdEyeChainEnum.BASE},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_EXIT_LIQUIDITY_MULTIPLE, **request
        )

        return cast(dict, response)

    def all_time_trades_single(
        self, *, address: str, time_frame: str, ui_amount_mode: Optional[str] = None
    ) -> dict:
        """Get trade statistics of a token over a time frame, up to its whole history.

        :param address:         The address of the token.
        :param time_frame:      ``1m``, ``5m``, ``30m``, ``1h``, ``2h``, ``4h``, ``8h``, ``24h``, ``3d``, ``7d``, ``14d``, ``30d``, ``90d``, ``180d``, ``1y`` or ``alltime``.
        :param ui_amount_mode:  Solana only. ``raw``, ``scaled`` or ``both`` amounts for scaled UI amount tokens. The server default applies when omitted.
        """
        params = {"address": address, "time_frame": time_frame}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_ALL_TIME_TRADES_SINGLE, **request
        )

        return cast(dict, response)

    @as_api_args
    def all_time_trades_multiple(
        self,
        *,
        addresses: str | list[str],
        time_frame: str,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get trade statistics of multiple tokens over a time frame, up to their whole history.

        :param addresses:       The addresses of the tokens, as a list or a comma-separated string.
        :param time_frame:      ``1m``, ``5m``, ``30m``, ``1h``, ``2h``, ``4h``, ``8h``, ``24h``, ``3d``, ``7d``, ``14d``, ``30d``, ``90d``, ``180d``, ``1y`` or ``alltime``.
        :param ui_amount_mode:  Solana only. ``raw``, ``scaled`` or ``both`` amounts for scaled UI amount tokens. The server default applies when omitted.
        """
        params = {"list_address": addresses, "time_frame": time_frame}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        # The API documents every param of this POST in the query and defines no body.
        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.TOKEN_ALL_TIME_TRADES_MULTIPLE, **request
        )

        return cast(dict, response)

    @as_api_args
    def fee_single(
        self, *, address: str, interval: Optional[str | list[str]] = None
    ) -> dict:
        """Solana only. Get the global fees paid on a token.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param address:     The address of the token.
        :param interval:    Up to 3 of ``alltime``, ``24h``, ``8h``, ``4h``, ``2h``, ``1h``, ``30m``, ``15m``, ``5m``, ``1m``. A list or a comma-separated string.
        """
        params: dict[str, object] = {"address": address}

        if interval is not None:
            params["interval"] = interval

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_FEE_SINGLE, **request)

        return cast(dict, response)

    @as_api_args
    def fee_multiple(
        self,
        *,
        addresses: str | list[str],
        interval: Optional[str | list[str]] = None,
    ) -> dict:
        """Solana only. Get the global fees paid on multiple tokens.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param addresses:   The addresses of the tokens, as a list or a comma-separated string.
        :param interval:    Up to 3 of ``alltime``, ``24h``, ``8h``, ``4h``, ``2h``, ``1h``, ``30m``, ``15m``, ``5m``, ``1m``. A list or a comma-separated string.
        """
        params = {"list_address": addresses}

        if interval is not None:
            params["interval"] = interval

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_FEE_MULTIPLE, **request)

        return cast(dict, response)

    def meme_detail_single(self, *, address: str) -> dict:
        """Get the details of a meme token.

        Chains: solana, bsc, monad, robinhood.

        :param address:     The address of the token.
        """
        request: BirdEyeRequestParams = {"params": {"address": address}}
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_MEME_DETAIL_SINGLE, **request
        )

        return cast(dict, response)

    @as_api_args
    def list_v3(
        self,
        *,
        sort_by: str,
        sort_type: str,
        platform_name: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        ui_amount_mode: Optional[str] = None,
        **filters: Optional[float],
    ) -> dict:
        """Get a filtered, sorted list of tokens.

        Chains: solana, base, bsc, ethereum, monad, fogo, mantle, hyperevm, megaeth, robinhood.

        Range filters are keyword arguments named ``min_<field>`` or ``max_<field>``, e.g.
        ``min_liquidity=1000`` or ``max_market_cap=5_000_000``. The fields are ``liquidity``,
        ``market_cap``, ``fdv``, ``recent_listing_time``, ``last_trade_unix_time``, ``holder``,
        ``global_fees_paid`` and the ``volume_<tf>_usd``, ``volume_<tf>_change_percent``,
        ``price_change_<tf>_percent`` and ``trade_<tf>_count`` families. Most fields take only one
        of the two bounds; see https://data.birdeye.so/docs/data-api/tokenmarket-list/get-defi-v3-token-list
        for the full list. ``None`` filters are not sent. Any other keyword raises ``TypeError``.

        :param sort_by:         ``liquidity``, ``market_cap``, ``fdv``, ``recent_listing_time``,
                                ``last_trade_unix_time``, ``holder``, ``global_fees_paid``, or one of
                                ``volume_<tf>_usd``, ``volume_<tf>_change_percent``,
                                ``price_change_<tf>_percent``, ``trade_<tf>_count``, where ``<tf>``
                                is ``1m``, ``5m``, ``30m``, ``1h``, ``2h``, ``4h``, ``8h``, ``24h``,
                                ``7d`` or ``30d``.
        :param sort_type:       ``asc`` or ``desc``.
        :param platform_name:   Token creation platform, e.g. ``pump.fun``.
        :param offset:          0 to 10000. ``offset + limit`` must not exceed 10000.
        :param limit:           1 to 100.
        :param ui_amount_mode:  Solana only. ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default applies when omitted.
        """
        _reject_non_range_kwargs("list_v3", filters)

        params: dict[str, object] = {"sort_by": sort_by, "sort_type": sort_type}
        optional = {
            "platform_name": platform_name,
            "offset": offset,
            "limit": limit,
            "ui_amount_mode": ui_amount_mode,
            **filters,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_LIST_V3, **request)

        return cast(dict, response)

    @as_api_args
    def list_v3_scroll(
        self,
        *,
        sort_by: Optional[str] = None,
        sort_type: Optional[str] = None,
        platform_name: Optional[str] = None,
        limit: Optional[int] = None,
        scroll_id: Optional[str] = None,
        ui_amount_mode: Optional[str] = None,
        **filters: Optional[float],
    ) -> dict:
        """Get a filtered, sorted list of tokens in batches of up to 5000, using a scroll cursor.

        Chains: solana, base, bsc, ethereum, monad, fogo, mantle, hyperevm, megaeth, robinhood.

        Set the sort and filters on the first call. To fetch the next batch, pass only
        ``scroll_id``, set to the ``next_scroll_id`` from the previous response. The API allows
        one ``scroll_id`` per account per 30 seconds.

        Range filters are keyword arguments named ``min_<field>`` or ``max_<field>``, e.g.
        ``min_liquidity=1000`` or ``max_market_cap=5_000_000``, with the same fields as
        :meth:`list_v3`; see https://data.birdeye.so/docs/data-api/tokenmarket-list/get-defi-v3-token-list-scroll
        for the full list. ``None`` filters are not sent. Any other keyword raises ``TypeError``.

        :param sort_by:         Any :meth:`list_v3` ``sort_by`` value. The server default is ``liquidity``.
        :param sort_type:       ``asc`` or ``desc``. The server default is ``desc``.
        :param platform_name:   Token creation platform, e.g. ``pump.fun``.
        :param limit:           1 to 5000.
        :param scroll_id:       The ``next_scroll_id`` returned by the previous scroll call.
        :param ui_amount_mode:  Solana only. ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default applies when omitted.
        """
        _reject_non_range_kwargs("list_v3_scroll", filters)

        optional = {
            "sort_by": sort_by,
            "sort_type": sort_type,
            "platform_name": platform_name,
            "limit": limit,
            "scroll_id": scroll_id,
            "ui_amount_mode": ui_amount_mode,
            **filters,
        }
        params = {k: v for k, v in optional.items() if v is not None}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_LIST_V3_SCROLL, **request)

        return cast(dict, response)

    @as_api_args
    def meme_list(
        self,
        *,
        sort_by: str,
        sort_type: str,
        source: Optional[str] = None,
        creator: Optional[str] = None,
        platform_id: Optional[str] = None,
        graduated: Optional[bool] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        **filters: Optional[float],
    ) -> dict:
        """Get a filtered, sorted list of meme tokens.

        Chains: solana, bsc, monad, robinhood.

        Range filters are keyword arguments named ``min_<field>`` or ``max_<field>``, e.g.
        ``min_progress_percent=80`` or ``max_creation_time=1700000000``. The fields are
        ``progress_percent``, ``graduated_time``, ``creation_time`` and every
        :meth:`list_v3` filter field. Most token-list fields take only one of the two bounds;
        see https://data.birdeye.so/docs/data-api/meme/get-defi-v3-token-meme-list for the full
        list. ``None`` filters are not sent. Any other keyword raises ``TypeError``.

        :param sort_by:         ``progress_percent``, ``graduated_time``, ``creation_time``, or any
                                :meth:`list_v3` ``sort_by`` value.
        :param sort_type:       ``asc`` or ``desc``.
        :param source:          ``all``, ``pump_dot_fun``, ``moonshot``, ``raydium_launchlab``,
                                ``meteora_dynamic_bonding_curve``, ``four.meme``, ``nad.fun``,
                                ``flap``, ``something``, ``lfj_token_mill``, ``ponsv2``,
                                ``long.xyz`` or ``bankr``. The server default is ``all``.
        :param creator:         The creator of the meme token.
        :param platform_id:     The program address of the meme platform.
        :param graduated:       Filter by whether the meme token has graduated.
        :param offset:          0 to 10000. ``offset + limit`` must not exceed 10000.
        :param limit:           1 to 100.
        """
        _reject_non_range_kwargs("meme_list", filters)

        params: dict[str, object] = {"sort_by": sort_by, "sort_type": sort_type}
        optional = {
            "source": source,
            "creator": creator,
            "platform_id": platform_id,
            "graduated": graduated,
            "offset": offset,
            "limit": limit,
            **filters,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_MEME_LIST, **request)

        return cast(dict, response)

    def holder_batch(
        self,
        *,
        wallets: str | Sequence[str],
        token_address: str,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Solana only. Get the balance of one token held by each of a list of wallets.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param wallets:         1 to 500 wallet addresses, as a list or a comma-separated string.
        :param token_address:   The address of the token.
        :param ui_amount_mode:  ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default is ``scaled``.
        """
        params = {} if ui_amount_mode is None else {"ui_amount_mode": ui_amount_mode}

        request: BirdEyeRequestParams = {
            "json": {"wallets": as_json_list(wallets), "token_address": token_address},
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.TOKEN_HOLDER_BATCH, **request
        )

        return cast(dict, response)

    @as_api_args
    def holder_profile(
        self,
        *,
        token_address: str,
        interval: Optional[str] = None,
        ui_amount_mode: Optional[str] = None,
        include_zero_balance: Optional[bool] = None,
    ) -> dict:
        """Get a holder summary of a token, broken down by holder tag.

        Chains: solana, robinhood. On Robinhood only the ``bundler``, ``sniper``,
        ``smart_trader`` and ``kol`` tags are computed, and amounts are raw.

        :param token_address:           The address of the token.
        :param interval:                Only ``1h`` is accepted, which is the server default.
        :param ui_amount_mode:          ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default is ``raw``.
        :param include_zero_balance:    Include holders whose balance is now zero. The server default is ``True``.
        """
        params: dict[str, object] = {"token_address": token_address}
        optional = {
            "interval": interval,
            "ui_amount_mode": ui_amount_mode,
            "include_zero_balance": include_zero_balance,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_HOLDER_PROFILE, **request)

        return cast(dict, response)

    @as_api_args
    def holder_positions(
        self,
        *,
        token_address: str,
        labels: Optional[str | list[str]] = None,
        sort_by: Optional[str] = None,
        order_type: Optional[str] = None,
        ui_amount_mode: Optional[str] = None,
        include_zero_balance: Optional[bool] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Get a page of wallet positions in a token, filtered by holder tag.

        Chains: solana, robinhood. On Robinhood only the ``bundler``, ``sniper``,
        ``smart_trader`` and ``kol`` labels are computed, wallet addresses are EIP-55
        checksummed, and amounts are raw.

        :param token_address:           The address of the token.
        :param labels:                  ``bundler``, ``sniper``, ``insider``, ``dev``, ``smart_trader``, ``kol`` or ``whales``. A list or a comma-separated string. The server default is ``bundler`` only.
        :param sort_by:                 Only ``amount`` is accepted, which is the server default.
        :param order_type:              ``asc`` or ``desc``. The server default is ``desc``.
        :param ui_amount_mode:          ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default is ``raw``.
        :param include_zero_balance:    Include holders whose balance is now zero. The server default is ``True``.
        :param offset:                  The offset. The server default is 0.
        :param limit:                   1 to 50. The server default is 50.
        """
        params: dict[str, object] = {"token_address": token_address}
        optional = {
            "labels": labels,
            "sort_by": sort_by,
            "order_type": order_type,
            "ui_amount_mode": ui_amount_mode,
            "include_zero_balance": include_zero_balance,
            "offset": offset,
            "limit": limit,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_HOLDER_POSITIONS, **request)

        return cast(dict, response)

    def first_buyers(
        self,
        *,
        token_address: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Get the earliest buyers of a token and whether they still hold, added or sold.

        Chains: solana, robinhood. On Robinhood only the ``bundler``, ``sniper``,
        ``smart_trader`` and ``kol`` tags are computed, and addresses are EIP-55 checksummed.

        :param token_address:   The address of the token.
        :param offset:          The offset. ``offset + limit`` must not exceed 1000. The server default is 0.
        :param limit:           1 to 100. The server default is 70.
        """
        params: dict[str, object] = {"token_address": token_address}
        optional = {"offset": offset, "limit": limit}
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_FIRST_BUYERS, **request)

        return cast(dict, response)

    @as_api_args
    def wallet_tags_tracker(
        self,
        *,
        token_address: str,
        time_from: int,
        time_to: Optional[int] = None,
        time_frame: Optional[str] = None,
        tags: Optional[str | list[str]] = None,
        top_10_holder: Optional[bool] = None,
        include_tag_combinations: Optional[bool] = None,
    ) -> dict:
        """Solana only. Get buy and sell activity of tagged wallets in a token, bucketed by time.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param token_address:               The address of the token.
        :param time_from:                   Start of the range, as a Unix timestamp.
        :param time_to:                     End of the range, as a Unix timestamp. The server default is now.
        :param time_frame:                  ``1s``, ``5s``, ``15s``, ``30s``, ``1m``, ``3m``, ``5m``, ``15m``, ``30m``, ``1h``, ``2h``, ``4h``, ``1D``, ``1W`` or ``1M``. The server default is ``1D``.
        :param tags:                        ``dev``, ``sniper``, ``smart_trader`` or ``kol``. A list or a comma-separated string. All tags when omitted.
        :param top_10_holder:               Include the ``top_10_holder`` series. The server default is ``False``.
        :param include_tag_combinations:    Include the ``tag_combinations`` block, the only block whose values are safe to sum. The server default is ``False``.
        """
        params: dict[str, object] = {
            "token_address": token_address,
            "time_from": time_from,
        }
        optional = {
            "time_to": time_to,
            "time_frame": time_frame,
            "tags": tags,
            "top_10_holder": top_10_holder,
            "include_tag_combinations": include_tag_combinations,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_WALLET_TAGS_TRACKER, **request
        )

        return cast(dict, response)

    @as_api_args
    def wallet_tags_tracker_details(
        self,
        *,
        token_address: str,
        time_from: int,
        time_frame: str,
        time_to: Optional[int] = None,
        tags: Optional[str | list[str]] = None,
        wallets: Optional[str | list[str]] = None,
        min_volume_usd: Optional[float] = None,
        top_10_holder: Optional[bool] = None,
        limit_wallet: Optional[int] = None,
        limit_bucket: Optional[int] = None,
    ) -> dict:
        """Solana only. Get the tagged wallets that traded a token in each time bucket.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param token_address:   The address of the token.
        :param time_from:       Start of the range, as a Unix timestamp.
        :param time_frame:      ``1s``, ``5s``, ``15s``, ``30s``, ``1m``, ``3m``, ``5m``, ``15m``, ``30m``, ``1h``, ``2h``, ``4h``, ``1D``, ``1W`` or ``1M``.
        :param time_to:         End of the range, as a Unix timestamp. The server default is now.
        :param tags:            ``dev``, ``sniper``, ``smart_trader`` or ``kol``. A list or a comma-separated string. All tags when omitted.
        :param wallets:         Up to 50 wallet addresses, as a list or a comma-separated string.
        :param min_volume_usd:  Only wallets whose USD volume in a bucket is at least this value. The server default is 0.
        :param top_10_holder:   Flag wallets among the top 10 holders (``is_top_10_holder``). The server default is ``False``.
        :param limit_wallet:    1 to 50 wallets per bucket, highest USD volume first. The server default is 10.
        :param limit_bucket:    1 to 300 buckets. Use ``next_time_from`` from the response to page on. The server default is 300.
        """
        params: dict[str, object] = {
            "token_address": token_address,
            "time_from": time_from,
            "time_frame": time_frame,
        }
        optional = {
            "time_to": time_to,
            "tags": tags,
            "wallets": wallets,
            "min_volume_usd": min_volume_usd,
            "top_10_holder": top_10_holder,
            "limit_wallet": limit_wallet,
            "limit_bucket": limit_bucket,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_WALLET_TAGS_TRACKER_DETAILS, **request
        )

        return cast(dict, response)

    @as_api_args
    def holder_distribution(
        self,
        *,
        token_address: str,
        address_type: Optional[str] = None,
        mode: Optional[str] = None,
        top_n: Optional[int] = None,
        min_percent: Optional[float] = None,
        max_percent: Optional[float] = None,
        include_list: Optional[bool] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Solana only. Get statistics on how a token's supply is spread across its holders.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param token_address:   The address of the token.
        :param address_type:    ``wallet`` or ``token_account``. The server default is ``wallet``.
        :param mode:            ``top`` (the top holders by share of supply) or ``percent`` (holders within a share-of-supply range). The server default is ``top``.
        :param top_n:           Number of top holders, used only with ``mode="top"``. The server default is 10.
        :param min_percent:     0 to 100. Minimum share of supply, used only with ``mode="percent"``.
        :param max_percent:     0 to 100. Maximum share of supply, used only with ``mode="percent"``.
        :param include_list:    Return the holder list. The server default is ``True``.
        :param offset:          The offset. ``offset + limit`` must not exceed 10000. The server default is 0.
        :param limit:           1 to 50. The server default is 50.
        """
        params: dict[str, object] = {"token_address": token_address}
        optional = {
            "address_type": address_type,
            "mode": mode,
            "top_n": top_n,
            "min_percent": min_percent,
            "max_percent": max_percent,
            "include_list": include_list,
            "offset": offset,
            "limit": limit,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.HOLDER_DISTRIBUTION, **request)

        return cast(dict, response)

    def holder_chart(
        self,
        *,
        token_address: str,
        chart_type: Optional[str] = None,
        from_time: Optional[int] = None,
        to_time: Optional[int] = None,
        mode: Optional[str] = None,
        percent_mode: Optional[str] = None,
        count: Optional[int] = None,
    ) -> dict:
        """Solana only. Get holder-count points over time for a token.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param token_address:   The address of the token.
        :param chart_type:      ``1d``, ``1h``, ``1m`` or ``1s``. ``1s`` covers only the last 3 days. The server default is ``1h``.
        :param from_time:       Start time, as a Unix timestamp. Sent as ``from``.
        :param to_time:         End time, as a Unix timestamp. Sent as ``to``.
        :param mode:            ``padding`` fills missing timestamps, ``no_fill`` returns only points where the value changes. The server default is ``padding``.
        :param percent_mode:    ``beginning`` compares each point with the first, ``previous`` with the one before. The server default is ``beginning``.
        :param count:           1 to 100 points. The server default is 20.
        """
        params: dict[str, object] = {"token_address": token_address}
        optional = {
            "chart_type": chart_type,
            "from": from_time,
            "to": to_time,
            "mode": mode,
            "percent_mode": percent_mode,
            "count": count,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.TOKEN_HOLDER_CHART, **request)

        return cast(dict, response)

    @as_api_args
    def tag_holdings_chart(
        self,
        *,
        token_address: str,
        chart_type: Optional[str] = None,
        tag_type: Optional[str | list[str]] = None,
        time_from: Optional[int] = None,
        time_to: Optional[int] = None,
    ) -> dict:
        """Solana only. Get holder and holding points over time for a token, grouped by holder tag.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param token_address:   The address of the token.
        :param chart_type:      ``1d``, ``1h`` or ``1m``. The server default is ``1d``.
        :param tag_type:        ``bundler`` or ``sniper``. A list or a comma-separated string. All tags when omitted.
        :param time_from:       Start time, as a Unix timestamp. The server default is 3 months ago.
        :param time_to:         End time, as a Unix timestamp. The server default is now.
        """
        params: dict[str, object] = {"token_address": token_address}
        optional = {
            "chart_type": chart_type,
            "tag_type": tag_type,
            "time_from": time_from,
            "time_to": time_to,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.TOKEN_TAG_HOLDINGS_CHART, **request
        )

        return cast(dict, response)

    def transfer_list(
        self,
        *,
        token_address: str,
        token_id: Optional[str] = None,
        action: Optional[str] = None,
        sort_type: Optional[str] = None,
        time_from: Optional[int] = None,
        time_to: Optional[int] = None,
        from_amount: Optional[float] = None,
        to_amount: Optional[float] = None,
        from_value: Optional[float] = None,
        to_value: Optional[float] = None,
        from_wallet: Optional[str] = None,
        to_wallet: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Get the transfers of a token.

        Chains: solana, robinhood. On Robinhood, page with ``cursor`` only: a page can hold fewer than ``limit`` items, or none, and still return ``next_cursor``, so keep paging until ``next_cursor`` is absent.

        :param token_address:   The address of the token.
        :param token_id:        Robinhood only. Token id of an ERC-721 or ERC-1155 token, as a decimal string. Needs a non-native ``token_address``.
        :param action:          ``transfer``, ``mint``, ``burn`` or ``set_authority`` (Solana only).
        :param sort_type:       Sort by time: ``asc`` or ``desc``.
        :param time_from:       Start time, as a Unix timestamp in seconds. On Robinhood the default is genesis.
        :param time_to:         End time, as a Unix timestamp in seconds. On Robinhood the default is now.
        :param from_amount:     Minimum token amount.
        :param to_amount:       Maximum token amount.
        :param from_value:      Minimum value in USD.
        :param to_value:        Maximum value in USD.
        :param from_wallet:     Only transfers sent by this wallet.
        :param to_wallet:       Only transfers received by this wallet.
        :param cursor:          The ``next_cursor`` of the previous page.
        :param limit:           Maximum number of results.
        """
        optional = {
            "token_id": token_id,
            "action": action,
            "sort_type": sort_type,
            "time_from": time_from,
            "time_to": time_to,
            "from_amount": from_amount,
            "to_amount": to_amount,
            "from_value": from_value,
            "to_value": to_value,
            "from_wallet": from_wallet,
            "to_wallet": to_wallet,
            "cursor": cursor,
            "limit": limit,
        }
        body: dict[str, object] = {"token_address": token_address}
        body.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"json": body}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.TOKEN_TRANSFER, **request
        )

        return cast(dict, response)

    def transfer_total(
        self,
        *,
        token_address: str,
        token_id: Optional[str] = None,
        action: Optional[str] = None,
        sort_type: Optional[str] = None,
        time_from: Optional[int] = None,
        time_to: Optional[int] = None,
        from_amount: Optional[float] = None,
        to_amount: Optional[float] = None,
        from_value: Optional[float] = None,
        to_value: Optional[float] = None,
        from_wallet: Optional[str] = None,
        to_wallet: Optional[str] = None,
    ) -> dict:
        """Get the total number of transfers of a token.

        Chains: solana, robinhood.

        :param token_address:   The address of the token.
        :param token_id:        Robinhood only. Token id of an ERC-721 or ERC-1155 token, as a decimal string. Needs a non-native ``token_address``.
        :param action:          ``transfer``, ``mint``, ``burn`` or ``set_authority`` (Solana only).
        :param sort_type:       Sort by time: ``asc`` or ``desc``.
        :param time_from:       Start time, as a Unix timestamp in seconds. On Robinhood the default is genesis.
        :param time_to:         End time, as a Unix timestamp in seconds. On Robinhood the default is now.
        :param from_amount:     Minimum token amount.
        :param to_amount:       Maximum token amount.
        :param from_value:      Minimum value in USD.
        :param to_value:        Maximum value in USD.
        :param from_wallet:     Only transfers sent by this wallet.
        :param to_wallet:       Only transfers received by this wallet.
        """
        optional = {
            "token_id": token_id,
            "action": action,
            "sort_type": sort_type,
            "time_from": time_from,
            "time_to": time_to,
            "from_amount": from_amount,
            "to_amount": to_amount,
            "from_value": from_value,
            "to_value": to_value,
            "from_wallet": from_wallet,
            "to_wallet": to_wallet,
        }
        body: dict[str, object] = {"token_address": token_address}
        body.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"json": body}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.TOKEN_TRANSFER_TOTAL, **request
        )

        return cast(dict, response)
