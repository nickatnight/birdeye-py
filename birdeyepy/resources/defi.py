from typing import Optional, cast

from birdeyepy.utils import (
    DEFAULT_SOL_ADDRESS,
    BirdEyeApiUrls,
    BirdEyeChainEnum,
    BirdEyeRequestParams,
    IHttp,
    as_api_args,
)


class DeFi:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    @as_api_args
    def price(
        self,
        *,
        address: Optional[str] = DEFAULT_SOL_ADDRESS,
        check_liquidity: Optional[int] = 100,
        include_liquidity: Optional[bool] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get price update of a token.

        :param address:             The address of the token.
        :param check_liquidity:     The minimum liquidity to check.
        :param include_liquidity:   Include liquidity in the response.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        params = {"address": address, "check_liquidity": check_liquidity}

        if include_liquidity is not None:
            params["include_liquidity"] = include_liquidity

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_PRICE, **request)

        return cast(dict, response)

    def history(
        self,
        *,
        time_from: int,
        time_to: int,
        address: Optional[str] = DEFAULT_SOL_ADDRESS,
        address_type: Optional[str] = "token",
        type_in_time: Optional[str] = "15m",
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get historical price line chart of a token.

        :param time_from:       Specify the start time using Unix timestamps in seconds
        :param time_to:         Specify the end time using Unix timestamps in seconds
        :param address:         The address of the token.
        :param address_type:    The type of the address...defaults to 'token'
        :param type_in_time:    The type of time...defaults to '15m'
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        params = {
            "address": address,
            "address_type": address_type,
            "type": type_in_time,
            "time_from": time_from,
            "time_to": time_to,
        }

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_HISTORY_PRICE, **request)

        return cast(dict, response)

    def supported_networks(self) -> dict:
        """Get a list of all supported networks."""
        response = self.http.send(path=BirdEyeApiUrls.DEFI_SUPPORTED_NETWORKS)

        return cast(dict, response)

    @as_api_args
    def price_multiple(
        self,
        *,
        addresses: list | str,
        check_liquidity: Optional[int] = 100,
        include_liquidity: Optional[bool] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get price updates of multiple tokens in a single API call. Maximum 100 tokens

        :param addresses:           The addresses of the tokens.
        :param check_liquidity:     The minimum liquidity to check.
        :param include_liquidity:   Include liquidity in the response.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        params = {"list_address": addresses, "check_liquidity": check_liquidity}

        if include_liquidity is not None:
            params["include_liquidity"] = include_liquidity

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_PRICE_MULTIPLE, **request)

        return cast(dict, response)

    def history_by_unix(
        self, *, address: str, unixtime: int, ui_amount_mode: Optional[str] = None
    ) -> dict:
        """Solana only. Get historical price of a token at a specific Unix time.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param address:         The address of the token.
        :param unixtime:        The Unix time.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        params = {"address": address, "unixtime": unixtime}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_HISTORY_PRICE_BY_UNIX, **request
        )

        return cast(dict, response)

    def trades_token(
        self,
        *,
        address: Optional[str] = DEFAULT_SOL_ADDRESS,
        tx_type: Optional[str] = "swap",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 50,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get trades of a token.

        :param address:     The address of the token.
        :param tx_type:     The type of transaction.
        :param sort_type:   The type of sorting.
        :param limit:       The limit.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {
            "address": address,
            "tx_type": tx_type,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
        }

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_TRADES_TOKEN, **request)

        return cast(dict, response)

    def trades_pair(
        self,
        *,
        address: str,
        tx_type: Optional[str] = "swap",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 50,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get list of trades of a certain pair or market.

        :param address:     The address of the token.
        :param tx_type:     The type of transaction.
        :param sort_type:   The type of sorting.
        :param limit:       The limit.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {
            "address": address,
            "tx_type": tx_type,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
        }

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_TRADES_PAIR, **request)

        return cast(dict, response)

    def trades_token_by_time(
        self,
        *,
        address: Optional[str] = DEFAULT_SOL_ADDRESS,
        tx_type: Optional[str] = "swap",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 50,
        before_time: Optional[int] = 0,
        after_time: Optional[int] = 0,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get list of trades of a token with time bound option.

        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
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
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_TRADES_TOKEN_BY_TIME, **request
        )

        return cast(dict, response)

    def trades_pair_by_time(
        self,
        *,
        address: Optional[str] = DEFAULT_SOL_ADDRESS,
        tx_type: Optional[str] = "swap",
        sort_type: Optional[str] = "desc",
        offset: Optional[int] = 0,
        limit: Optional[int] = 50,
        before_time: Optional[int] = 0,
        after_time: Optional[int] = 0,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get list of trades of a certain pair or market with time bound option.

        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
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
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_TRADES_PAIR_BY_TIME, **request
        )

        return cast(dict, response)

    def ohlcv(
        self,
        *,
        address: str,
        time_from: int,
        time_to: int,
        type_in_time: Optional[str] = "15m",
        currency: Optional[str] = None,
        chart_type: Optional[str] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get OHLCV price of a token.

        .. deprecated:: 0.0.10
            Birdeye deprecated this endpoint and replaced it with ``defi/v3/ohlcv``. Use :meth:`ohlcv_v3` instead.

        :param address:         The address of the token.
        :param time_from:       Specify the start time using Unix timestamps in seconds
        :param time_to:         Specify the end time using Unix timestamps in seconds
        :param type_in_time:    The type of time...defaults to '15m'
        :param currency:        ``usd`` or ``native`` (Solana only). The server default applies when omitted.
        :param chart_type:      ``price`` or ``mcap``. The server default applies when omitted.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        params = {
            "address": address,
            "time_from": time_from,
            "time_to": time_to,
            "type": type_in_time,
        }
        optional = {
            "currency": currency,
            "chart_type": chart_type,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_OHLCV, **request)

        return cast(dict, response)

    def ohlcv_pair(
        self,
        *,
        address: str,
        time_from: int,
        time_to: int,
        type_in_time: Optional[str] = "15m",
    ) -> dict:
        """Get OHLCV price of a pair.

        .. deprecated:: 0.0.10
            Birdeye deprecated this endpoint and replaced it with ``defi/v3/ohlcv/pair``. Use :meth:`ohlcv_pair_v3` instead.

        :param address:         The address of the token.
        :param time_from:       Specify the start time using Unix timestamps in seconds
        :param time_to:         Specify the end time using Unix timestamps in seconds
        :param type_in_time:    The type of time...defaults to '15m'
        """
        params = {
            "address": address,
            "time_from": time_from,
            "time_to": time_to,
            "type": type_in_time,
        }

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_OHLCV_PAIR, **request)

        return cast(dict, response)

    @as_api_args
    def ohlcv_v3(
        self,
        *,
        address: str,
        type_in_time: str,
        time_from: Optional[int] = None,
        time_to: Optional[int] = None,
        currency: Optional[str] = None,
        chart_type: Optional[str] = None,
        ui_amount_mode: Optional[str] = None,
        mode: Optional[str] = None,
        count_limit: Optional[int] = None,
        padding: Optional[bool] = None,
        outlier: Optional[bool] = None,
    ) -> dict:
        """Get OHLCV price of a token (V3).

        :param address:         The address of the token.
        :param type_in_time:    The candle time frame: ``1s``, ``15s``, ``30s``, ``1m``, ``3m``, ``5m``, ``15m``, ``30m``, ``1H``, ``2H``, ``4H``, ``6H``, ``8H``, ``12H``, ``1D``, ``3D``, ``1W`` or ``1M``.
        :param time_from:       Start time as a Unix timestamp in seconds. Range mode needs both ``time_from`` and ``time_to``; count mode needs exactly one of them.
        :param time_to:         End time as a Unix timestamp in seconds. Range mode needs both ``time_from`` and ``time_to``; count mode needs exactly one of them.
        :param currency:        ``usd`` or ``native`` (Solana only). The server default applies when omitted.
        :param chart_type:      ``price`` or ``mcap``. The server default applies when omitted.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        :param mode:            ``range`` (candles between ``time_from`` and ``time_to``) or ``count`` (up to ``count_limit`` candles from one time bound). The server default applies when omitted.
        :param count_limit:     Maximum number of candles, used with ``mode="count"``. The server default applies when omitted.
        :param padding:         Pad empty candles. The server default applies when omitted.
        :param outlier:         ``True`` applies Birdeye outlier filtering; ``False`` returns raw candles. The server default applies when omitted.
        """
        params: dict[str, object] = {
            "address": address,
            "type": type_in_time,
        }
        optional = {
            "time_from": time_from,
            "time_to": time_to,
            "currency": currency,
            "chart_type": chart_type,
            "ui_amount_mode": ui_amount_mode,
            "mode": mode,
            "count_limit": count_limit,
            "padding": padding,
            "outlier": outlier,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_OHLCV_V3, **request)

        return cast(dict, response)

    @as_api_args
    def ohlcv_pair_v3(
        self,
        *,
        address: str,
        type_in_time: str,
        time_from: Optional[int] = None,
        time_to: Optional[int] = None,
        mode: Optional[str] = None,
        count_limit: Optional[int] = None,
        padding: Optional[bool] = None,
        outlier: Optional[bool] = None,
        inversion: Optional[bool] = None,
    ) -> dict:
        """Get OHLCV price of a pair (V3).

        :param address:         The address of the pair.
        :param type_in_time:    The candle time frame: ``1s``, ``15s``, ``30s``, ``1m``, ``3m``, ``5m``, ``15m``, ``30m``, ``1H``, ``2H``, ``4H``, ``6H``, ``8H``, ``12H``, ``1D``, ``3D``, ``1W`` or ``1M``.
        :param time_from:       Start time as a Unix timestamp in seconds. Range mode needs both ``time_from`` and ``time_to``; count mode needs exactly one of them.
        :param time_to:         End time as a Unix timestamp in seconds. Range mode needs both ``time_from`` and ``time_to``; count mode needs exactly one of them.
        :param mode:            ``range`` (candles between ``time_from`` and ``time_to``) or ``count`` (up to ``count_limit`` candles from one time bound). The server default applies when omitted.
        :param count_limit:     Maximum number of candles, used with ``mode="count"``. The server default applies when omitted.
        :param padding:         Pad empty candles. The server default applies when omitted.
        :param outlier:         ``True`` applies Birdeye outlier filtering; ``False`` returns raw candles. The server default applies when omitted.
        :param inversion:       Invert base and quote of the pair. The server default applies when omitted.
        """
        params: dict[str, object] = {
            "address": address,
            "type": type_in_time,
        }
        optional = {
            "time_from": time_from,
            "time_to": time_to,
            "mode": mode,
            "count_limit": count_limit,
            "padding": padding,
            "outlier": outlier,
            "inversion": inversion,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_OHLCV_PAIR_V3, **request)

        return cast(dict, response)

    def ohlcv_base_quote(
        self,
        *,
        base_address: str,
        quote_address: str,
        type_in_time: str,
        time_from: int,
        time_to: int,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get OHLCV price of a base token quoted in another token.

        :param base_address:    The address of the base token.
        :param quote_address:   The address of the quote token.
        :param type_in_time:    The candle time frame: ``1m``, ``3m``, ``5m``, ``15m``, ``30m``, ``1H``, ``2H``, ``4H``, ``6H``, ``8H``, ``12H``, ``1D``, ``3D``, ``1W`` or ``1M``.
        :param time_from:       Specify the start time using Unix timestamps in seconds
        :param time_to:         Specify the end time using Unix timestamps in seconds
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        params = {
            "base_address": base_address,
            "quote_address": quote_address,
            "type": type_in_time,
            "time_from": time_from,
            "time_to": time_to,
        }

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_OHLCV_BASE_QUOTE, **request)

        return cast(dict, response)

    def volume_price_single(
        self,
        *,
        address: str,
        type_in_time: Optional[str] = "24h",
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get volume and price of a token.

        :param address:         The address of the token.
        :param type_in_time:    The type of time...defaults to '24h'
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        params = {"address": address, "type": type_in_time}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_VOLUME_SINGLE, **request)

        return cast(dict, response)

    @as_api_args
    def volume_price_multiple(
        self,
        *,
        addresses: list | str,
        type_in_time: Optional[str] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get volume and price of multiple tokens in a single API call.

        :param addresses:       The addresses of the tokens, as a list or a comma-separated string.
        :param type_in_time:    The time frame: ``1h``, ``2h``, ``4h``, ``8h`` or ``24h``. The server default applies when omitted.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw``, ``scaled`` or ``both``. The server default applies when omitted.
        """
        body = {"list_address": addresses}
        params = {}

        if type_in_time is not None:
            body["type"] = type_in_time

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"json": body, "params": params}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.DEFI_VOLUME_MULTIPLE, **request
        )

        return cast(dict, response)

    def liquidity_ohlc_pair(
        self,
        *,
        address: str,
        time: Optional[int] = None,
        direction: Optional[str] = None,
        count: Optional[int] = None,
    ) -> dict:
        """Solana only. Get liquidity OHLC candles of a pair.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param address:     The address of the pair.
        :param time:        Anchor time as a Unix timestamp in seconds. The server uses the latest data point when omitted.
        :param direction:   ``back`` (older records) or ``forward`` (newer records). The server default is ``back``.
        :param count:       Maximum number of records, 1 to 100. The server default is 100.
        """
        params: dict[str, object] = {"address": address}
        optional = {"time": time, "direction": direction, "count": count}
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_LIQUIDITY_OHLC_PAIR, **request
        )

        return cast(dict, response)

    def liquidity_ohlc_token(
        self,
        *,
        address: str,
        resolution: Optional[str] = None,
        time: Optional[int] = None,
        direction: Optional[str] = None,
        count: Optional[int] = None,
    ) -> dict:
        """Solana only. Get OHLC candles of a token's total, exit and stable liquidity.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param address:     The address of the token.
        :param resolution:  Candle size: ``1m``, ``5m``, ``15m``, ``30m``, ``1h``, ``4h`` or ``1D``. The server default is ``1m``.
        :param time:        Anchor time as a Unix timestamp in seconds. The server uses the latest data point when omitted.
        :param direction:   ``back`` (older records) or ``forward`` (newer records). The server default is ``back``.
        :param count:       Maximum number of records, 1 to 100. The server default is 100.
        """
        params: dict[str, object] = {"address": address}
        optional = {
            "resolution": resolution,
            "time": time,
            "direction": direction,
            "count": count,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_LIQUIDITY_OHLC_TOKEN, **request
        )

        return cast(dict, response)

    def liquidity_history_token(
        self,
        *,
        address: str,
        resolution: Optional[str] = None,
        time: Optional[int] = None,
        direction: Optional[str] = None,
        count: Optional[int] = None,
    ) -> dict:
        """Solana only. Get liquidity snapshots of a token, one per liquidity candle.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param address:     The address of the token.
        :param resolution:  Candle size: ``1m``, ``5m``, ``15m``, ``30m``, ``1h``, ``4h`` or ``1D``. The server default is ``1m``.
        :param time:        Anchor time as a Unix timestamp in seconds. The server uses the latest data point when omitted.
        :param direction:   ``back`` (older records) or ``forward`` (newer records). The server default is ``back``.
        :param count:       Maximum number of records, 1 to 100. The server default is 100.
        """
        params: dict[str, object] = {"address": address}
        optional = {
            "resolution": resolution,
            "time": time,
            "direction": direction,
            "count": count,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_LIQUIDITY_HISTORY_TOKEN, **request
        )

        return cast(dict, response)

    @as_api_args
    def liquidity_history_pair(
        self,
        *,
        address: str,
        unix_time: Optional[int] = None,
        block_number: Optional[int] = None,
        step: Optional[int] = None,
        skip_empty: Optional[bool] = None,
        direction: Optional[str] = None,
        count: Optional[int] = None,
    ) -> dict:
        """Solana only. Get point-in-time liquidity snapshots of a pair.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        ``unix_time`` and ``block_number`` are mutually exclusive; pass at most one.

        :param address:         The address of the pair.
        :param unix_time:       Anchor time as a Unix timestamp in seconds. The server uses the latest data when neither ``unix_time`` nor ``block_number`` is set.
        :param block_number:    Anchor Solana slot. Pagination cursors use slots when this is set.
        :param step:            Sampling interval, in slots with ``block_number`` or in seconds with ``unix_time``. The server returns raw snapshots when omitted.
        :param skip_empty:      With ``step``: ``True`` skips repeated snapshots; ``False`` fills each point with the latest snapshot at or before it. The server default is ``False``.
        :param direction:       ``back`` (older records) or ``forward`` (newer records). The server default is ``back``.
        :param count:           Maximum number of records, 1 to 100. The server default is 1.
        """
        params: dict[str, object] = {"address": address}
        optional = {
            "unix_time": unix_time,
            "block_number": block_number,
            "step": step,
            "skip_empty": skip_empty,
            "direction": direction,
            "count": count,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_LIQUIDITY_HISTORY_PAIR, **request
        )

        return cast(dict, response)

    def liquidity_latest_token(self, *, addresses: list[str]) -> dict:
        """Solana only. Get the latest total, exit and stable liquidity and price of tokens.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param addresses:   The addresses of the tokens, sent as a JSON list. Lite plans accept 1 address; Starter and higher accept up to 100.
        """
        request: BirdEyeRequestParams = {
            "json": {"addresses": addresses},
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.DEFI_LIQUIDITY_LATEST_TOKEN, **request
        )

        return cast(dict, response)

    def trades_v3(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        sort_by: Optional[str] = None,
        sort_type: Optional[str] = None,
        tx_type: Optional[str] = None,
        source: Optional[str] = None,
        owner: Optional[str] = None,
        pool_id: Optional[str] = None,
        before_time: Optional[int] = None,
        after_time: Optional[int] = None,
        before_block_number: Optional[int] = None,
        after_block_number: Optional[int] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get trades across all tokens and pairs (V3).

        :param offset:              Number of records to skip. The server default is 0; ``offset`` + ``limit`` must be 10000 or less.
        :param limit:               Maximum number of records, 1 to 100. The server default is 100.
        :param sort_by:             ``block_unix_time`` or ``block_number``. The server default is ``block_unix_time``.
        :param sort_type:           Only ``desc`` is accepted, which is the server default.
        :param tx_type:             ``swap``, ``add``, ``remove`` or ``all``. The server default is ``swap``.
        :param source:              Solana only. The AMM that executed the trade, such as ``raydium``, ``orca``, ``meteora_dlmm`` or ``pump_amm``. See the Birdeye docs for the full list.
        :param owner:               Only trades made by this wallet address.
        :param pool_id:             Only trades in this pool.
        :param before_time:         Only trades before this Unix timestamp in seconds.
        :param after_time:          Only trades after this Unix timestamp in seconds.
        :param before_block_number: Only trades before this block number.
        :param after_block_number:  Only trades after this block number.
        :param ui_amount_mode:      Solana only. ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default is ``scaled``.
        """
        optional = {
            "offset": offset,
            "limit": limit,
            "sort_by": sort_by,
            "sort_type": sort_type,
            "tx_type": tx_type,
            "source": source,
            "owner": owner,
            "pool_id": pool_id,
            "before_time": before_time,
            "after_time": after_time,
            "before_block_number": before_block_number,
            "after_block_number": after_block_number,
            "ui_amount_mode": ui_amount_mode,
        }
        params = {k: v for k, v in optional.items() if v is not None}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_TRADES_V3, **request)

        return cast(dict, response)

    def trades_token_v3(
        self,
        *,
        address: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        sort_by: Optional[str] = None,
        sort_type: Optional[str] = None,
        tx_type: Optional[str] = None,
        source: Optional[str] = None,
        owner: Optional[str] = None,
        pool_id: Optional[str] = None,
        before_time: Optional[int] = None,
        after_time: Optional[int] = None,
        before_block_number: Optional[int] = None,
        after_block_number: Optional[int] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get trades of a token (V3).

        :param address:             The address of the token.
        :param offset:              Number of records to skip. The server default is 0; ``offset`` + ``limit`` must be 10000 or less.
        :param limit:               Maximum number of records, 1 to 100. The server default is 100.
        :param sort_by:             ``block_unix_time`` or ``block_number``. The server default is ``block_unix_time``.
        :param sort_type:           Only ``desc`` is accepted, which is the server default.
        :param tx_type:             ``swap``, ``buy``, ``sell``, ``add``, ``remove`` or ``all``. The server default is ``swap``.
        :param source:              Solana only. The AMM that executed the trade, such as ``raydium``, ``orca``, ``meteora_dlmm`` or ``pump_amm``. See the Birdeye docs for the full list.
        :param owner:               Only trades made by this wallet address.
        :param pool_id:             Only trades in this pool.
        :param before_time:         Only trades before this Unix timestamp in seconds.
        :param after_time:          Only trades after this Unix timestamp in seconds.
        :param before_block_number: Only trades before this block number.
        :param after_block_number:  Only trades after this block number.
        :param ui_amount_mode:      Solana only. ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default is ``scaled``.
        """
        params: dict[str, object] = {"address": address}
        optional = {
            "offset": offset,
            "limit": limit,
            "sort_by": sort_by,
            "sort_type": sort_type,
            "tx_type": tx_type,
            "source": source,
            "owner": owner,
            "pool_id": pool_id,
            "before_time": before_time,
            "after_time": after_time,
            "before_block_number": before_block_number,
            "after_block_number": after_block_number,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_TRADES_TOKEN_V3, **request)

        return cast(dict, response)

    def trades_recent_v3(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        tx_type: Optional[str] = None,
        owner: Optional[str] = None,
        before_time: Optional[int] = None,
        after_time: Optional[int] = None,
        before_block_number: Optional[int] = None,
        after_block_number: Optional[int] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get the most recent trades across all tokens and pairs (V3).

        :param offset:              Number of records to skip. The server default is 0; ``offset`` + ``limit`` must be 10000 or less.
        :param limit:               Maximum number of records, 1 to 500. The server default is 100.
        :param tx_type:             ``swap``, ``add``, ``remove`` or ``all``. The server default is ``swap``.
        :param owner:               Only trades made by this wallet address.
        :param before_time:         Only trades before this Unix timestamp in seconds.
        :param after_time:          Only trades after this Unix timestamp in seconds.
        :param before_block_number: Only trades before this block number.
        :param after_block_number:  Only trades after this block number.
        :param ui_amount_mode:      Solana only. ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default is ``scaled``.
        """
        optional = {
            "offset": offset,
            "limit": limit,
            "tx_type": tx_type,
            "owner": owner,
            "before_time": before_time,
            "after_time": after_time,
            "before_block_number": before_block_number,
            "after_block_number": after_block_number,
            "ui_amount_mode": ui_amount_mode,
        }
        params = {k: v for k, v in optional.items() if v is not None}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.DEFI_TRADES_RECENT_V3, **request)

        return cast(dict, response)

    def trades_token_by_volume_v3(
        self,
        *,
        token_address: str,
        volume_type: str,
        sort_type: str,
        min_volume: Optional[float] = None,
        max_volume: Optional[float] = None,
        sort_by: Optional[str] = None,
        tx_type: Optional[str] = None,
        source: Optional[str] = None,
        owner: Optional[str] = None,
        before_time: Optional[int] = None,
        after_time: Optional[int] = None,
        ui_amount_mode: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Solana only. Get trades of a token filtered by trade volume (V3).

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param token_address:   The address of the token.
        :param volume_type:     Unit of ``min_volume`` and ``max_volume``: ``usd`` or ``amount``.
        :param sort_type:       ``desc`` or ``asc``.
        :param min_volume:      Only trades with at least this volume.
        :param max_volume:      Only trades with at most this volume.
        :param sort_by:         ``block_unix_time`` or ``block_number``. The server default is ``block_unix_time``.
        :param tx_type:         ``swap``, ``buy``, ``sell``, ``add``, ``remove`` or ``all``. The server default is ``swap``.
        :param source:          The AMM that executed the trade, such as ``raydium``, ``orca``, ``meteora_dlmm`` or ``pump_amm``. See the Birdeye docs for the full list.
        :param owner:           Only trades made by this wallet address.
        :param before_time:     Only trades before this Unix timestamp in seconds.
        :param after_time:      Only trades after this Unix timestamp in seconds.
        :param ui_amount_mode:  ``raw`` or ``scaled`` amounts for scaled UI amount tokens. The server default is ``scaled``.
        :param offset:          Number of records to skip. The server default is 0; ``offset`` + ``limit`` must be 10000 or less.
        :param limit:           Maximum number of records, 1 to 500. The server default is 100.
        """
        params: dict[str, object] = {
            "token_address": token_address,
            "volume_type": volume_type,
            "sort_type": sort_type,
        }
        optional = {
            "min_volume": min_volume,
            "max_volume": max_volume,
            "sort_by": sort_by,
            "tx_type": tx_type,
            "source": source,
            "owner": owner,
            "before_time": before_time,
            "after_time": after_time,
            "ui_amount_mode": ui_amount_mode,
            "offset": offset,
            "limit": limit,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.DEFI_TRADES_TOKEN_BY_VOLUME_V3, **request
        )

        return cast(dict, response)

    def mint_burn_txs(
        self,
        *,
        address: str,
        sort_type: str,
        tx_type: str,
        sort_by: str = "block_time",
        after_time: Optional[int] = None,
        before_time: Optional[int] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Solana only. Get mint and burn transactions of a token.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param address:     The address of the token.
        :param sort_type:   ``desc`` or ``asc``.
        :param tx_type:     ``all``, ``mint`` or ``burn``. Sent as the API's ``type``.
        :param sort_by:     Only ``block_time`` is accepted. Always sent, because the API requires it.
        :param after_time:  Only transactions after this Unix timestamp in seconds.
        :param before_time: Only transactions before this Unix timestamp in seconds.
        :param offset:      Number of records to skip. The server default is 0; ``offset`` + ``limit`` must be 10000 or less.
        :param limit:       Maximum number of records, 1 to 100. The server default is 100.
        """
        params: dict[str, object] = {
            "address": address,
            "sort_by": sort_by,
            "sort_type": sort_type,
            "type": tx_type,
        }
        optional = {
            "after_time": after_time,
            "before_time": before_time,
            "offset": offset,
            "limit": limit,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.DEFI_MINT_BURN_TXS, **request)

        return cast(dict, response)

    def latest_block(self) -> dict:
        """Get the latest block number of trades on a chain.

        Chains: solana (the server default), ethereum, bsc, base, robinhood, arc, sui, mantle, hyperevm, arbitrum, avalanche, optimism, polygon, zksync, monad, aptos, fogo, megaeth.
        """
        response = self.http.send(path=BirdEyeApiUrls.DEFI_V3_TXS_LATEST_BLOCK)

        return cast(dict, response)
