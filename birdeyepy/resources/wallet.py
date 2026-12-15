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


class Wallet:
    """The api is still in beta and may change in the future."""

    def __init__(self, http: IHttp) -> None:
        self.http = http

    def supported_networks(self) -> dict:
        """Get supported networks."""
        response = self.http.send(path=BirdEyeApiUrls.WALLET_SUPPORTED_NETWORKS)

        return cast(dict, response)

    def portfolio(self, wallet: str, *, ui_amount_mode: Optional[str] = None) -> dict:
        """Solana only. Get portfolio of a wallet.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        .. deprecated:: 0.0.10
            Birdeye deprecated this endpoint and replaced it with ``wallet/v2/current-net-worth``. Use :meth:`current_net_worth` instead.

        :param wallet:          The address of the wallet.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {"wallet": wallet}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.WALLET_PORTFOLIO, **request)

        return cast(dict, response)

    def portfolio_multichain(self, wallet: str) -> dict:
        """Get portfolio of a wallet across multiple chains.

        .. note::
            Birdeye no longer documents this endpoint, so it may stop working.

        :param wallet:      The address of the wallet.
        """
        params = {"wallet": wallet}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.WALLET_PORTFOLIO_MULTICHAIN, **request
        )

        return cast(dict, response)

    def token_balance(
        self, wallet: str, token_address: str, *, ui_amount_mode: Optional[str] = None
    ) -> dict:
        """Get token balance of a wallet.

        :param wallet:          The address of the wallet.
        :param token_address:   The address of the token.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {"wallet": wallet, "token_address": token_address}

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.WALLET_TOKEN_BALANCE, **request)

        return cast(dict, response)

    def transaction_history(
        self,
        wallet: str,
        limit: Optional[int] = 100,
        before: Optional[str] = None,
        *,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Solana only. Get transaction history of a wallet.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param wallet:      The address of the wallet.
        :param limit:       The number of results to return.
        :param before:      A transaction hash to traverse starting from. Only works with Solana
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled``. The server default applies when omitted.
        """
        params = {"wallet": wallet, "limit": limit}

        if before is not None:
            params["before"] = before

        if ui_amount_mode is not None:
            params["ui_amount_mode"] = ui_amount_mode

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.WALLET_TRANSACTION_HISTORY, **request
        )

        return cast(dict, response)

    def transaction_history_multichain(self, wallet: str) -> dict:
        """Get transaction history of a wallet across multiple chains.

        .. note::
            Birdeye no longer documents this endpoint, so it may stop working.

        :param wallet:      The address of the wallet.
        """
        params = {"wallet": wallet}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.WALLET_TRANSACTION_HISTORY_MULTICHAIN, **request
        )

        return cast(dict, response)

    def transaction_simulation(
        self, from_address: str, to_address: str, value: str, data: str
    ) -> dict:
        """Simulate a transaction.

        .. note::
            Birdeye no longer documents this endpoint, so it may stop working.

        :param from_address:    The address of the sender.
        :param to_address:      The address of the receiver.
        :param value:           The value to send.
        :param data:            The data to send.
        """
        params = {"from": from_address, "to": to_address, "value": value, "data": data}

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.WALLET_TRANSACTION_SIMULATION, **request
        )

        return cast(dict, response)

    @as_api_args
    def current_net_worth(
        self,
        *,
        wallet: str,
        sort_type: str,
        filter_value: Optional[float] = None,
        sort_by: Optional[str] = None,
        flags: Optional[str | list[str]] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> dict:
        """Get the current net worth of a wallet and the value of each token it holds.

        Chains: solana, robinhood. On Robinhood, values the API can't price are ``null``.

        :param wallet:          The address of the wallet.
        :param sort_type:       ``asc`` or ``desc``.
        :param filter_value:    Minimum USD value of a token to include it.
        :param sort_by:         ``value``, the server default.
        :param flags:           ``include_low_liquidity``, as a list or a comma-separated string. By default tokens with under $100 liquidity are left out.
        :param limit:           1 to 100. The server default is 20.
        :param offset:          0 to 10000.
        """
        params: dict[str, object] = {"wallet": wallet, "sort_type": sort_type}
        optional = {
            "filter_value": filter_value,
            "sort_by": sort_by,
            "flags": flags,
            "limit": limit,
            "offset": offset,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(
            path=BirdEyeApiUrls.WALLET_CURRENT_NET_WORTH, **request
        )

        return cast(dict, response)

    @as_api_args
    def net_worth(
        self,
        *,
        wallet: str,
        sort_type: str,
        includes: Optional[str | list[str]] = None,
        count: Optional[int] = None,
        direction: Optional[str] = None,
        time: Optional[str] = None,
        type_in_time: Optional[str] = None,
    ) -> dict:
        """Solana only. Get a chart of a wallet's net worth over time.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param wallet:          The address of the wallet.
        :param sort_type:       ``asc`` or ``desc``.
        :param includes:        ``include_low_liquidity``, as a list or a comma-separated string. By default tokens with under $100 liquidity are left out.
        :param count:           Number of data points, 1 to 90. The server default is 7.
        :param direction:       ``back`` (the server default) or ``forward`` from ``time``.
        :param time:            The point to count from, e.g. ``"2025-07-30 02:00:00"``. The server default is now.
        :param type_in_time:    Interval between points: ``1d`` (the server default, full history), ``1h``, ``4h`` (last 365 days), ``5m`` (last 30 days) or ``15m`` (last 90 days). Sent as ``type``.
        """
        params: dict[str, object] = {"wallet": wallet, "sort_type": sort_type}
        optional = {
            "includes": includes,
            "count": count,
            "direction": direction,
            "time": time,
            "type": type_in_time,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.WALLET_NET_WORTH, **request)

        return cast(dict, response)

    @as_api_args
    def net_worth_details(
        self,
        *,
        wallet: str,
        sort_type: str,
        time: Optional[str] = None,
        includes: Optional[str | list[str]] = None,
        type_in_time: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> dict:
        """Solana only. Get a wallet's net worth and token values at one point in time.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param wallet:          The address of the wallet.
        :param sort_type:       ``asc`` or ``desc``.
        :param time:            The point in time, e.g. ``"2025-07-30 02:00:00"``. The server default is now.
        :param includes:        ``include_low_liquidity``, as a list or a comma-separated string. By default tokens with under $100 liquidity are left out.
        :param type_in_time:    ``1d`` (the server default, full history), ``1h``, ``4h`` (last 365 days), ``5m`` (last 30 days) or ``15m`` (last 90 days). Sent as ``type``.
        :param limit:           1 to 100. The server default is 20.
        :param offset:          0 to 10000.
        """
        params: dict[str, object] = {"wallet": wallet, "sort_type": sort_type}
        optional = {
            "time": time,
            "includes": includes,
            "type": type_in_time,
            "limit": limit,
            "offset": offset,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.WALLET_NET_WORTH_DETAILS, **request
        )

        return cast(dict, response)

    def net_worth_summary_multiple(self, *, wallets: str | Sequence[str]) -> dict:
        """Solana only. Get the current net worth of each of a list of wallets.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param wallets:     1 to 100 wallet addresses, as a list or a comma-separated string.
        """
        request: BirdEyeRequestParams = {
            "json": {"wallets": as_json_list(wallets)},
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            method="POST",
            path=BirdEyeApiUrls.WALLET_NET_WORTH_SUMMARY_MULTIPLE,
            **request,
        )

        return cast(dict, response)

    def first_funded(
        self, *, wallets: str | Sequence[str], token_address: Optional[str] = None
    ) -> dict:
        """Solana only. Get the first transaction that funded each of a list of wallets.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param wallets:         1 to 50 wallet addresses, as a list or a comma-separated string.
        :param token_address:   Find each wallet's first funding with this token. By default the first funding with any token is returned.
        """
        body: dict[str, object] = {"wallets": as_json_list(wallets)}

        if token_address is not None:
            body["token_address"] = token_address

        request: BirdEyeRequestParams = {
            "json": body,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.WALLET_TX_FIRST_FUNDED, **request
        )

        return cast(dict, response)

    def funded_by(self, *, wallet: str) -> dict:
        """Solana only. Get the earliest native SOL funders of a wallet.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param wallet:      The address of the wallet.
        """
        request: BirdEyeRequestParams = {
            "params": {"wallet": wallet},
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.WALLET_FUNDED_BY, **request)

        return cast(dict, response)

    def leaderboard(
        self,
        *,
        from_value: Optional[float] = None,
        to_value: Optional[float] = None,
        sort_by: Optional[str] = None,
        interval: Optional[str] = None,
        pnl_method: Optional[str] = None,
        min_trade: Optional[int] = None,
        max_trade: Optional[int] = None,
        min_volume_usd: Optional[float] = None,
        max_volume_usd: Optional[float] = None,
        min_realized_pnl: Optional[float] = None,
        max_realized_pnl: Optional[float] = None,
        min_unrealized_pnl: Optional[float] = None,
        max_unrealized_pnl: Optional[float] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> dict:
        """Solana only. Get a leaderboard of wallets ranked by net worth, trading or PnL.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param from_value:          Minimum wallet net worth in USD, at least 100000 (the server default).
        :param to_value:            Maximum wallet net worth in USD, at least 100000 and above ``from_value``.
        :param sort_by:             ``total_value`` (the server default), ``trade_count``, ``volume_usd``, ``realized_pnl`` or ``unrealized_pnl``.
        :param interval:            ``30m``, ``1h``, ``2h``, ``4h``, ``6h``, ``8h``, ``12h``, ``24h``, ``2d``, ``3d``, ``7d`` (the server default), ``14d``, ``30d``, ``60d``, ``90d`` or ``all_time``.
        :param pnl_method:          ``net_cash`` (the server default) or ``wac``.
        :param min_trade:           Minimum number of trades in ``interval``.
        :param max_trade:           Maximum number of trades in ``interval``.
        :param min_volume_usd:      Minimum trading volume in USD.
        :param max_volume_usd:      Maximum trading volume in USD.
        :param min_realized_pnl:    Minimum realized PnL in USD.
        :param max_realized_pnl:    Maximum realized PnL in USD.
        :param min_unrealized_pnl:  Minimum unrealized PnL in USD.
        :param max_unrealized_pnl:  Maximum unrealized PnL in USD.
        :param limit:               1 to 100. The server default is 20.
        :param offset:              0 to 10000.
        """
        optional = {
            "from_value": from_value,
            "to_value": to_value,
            "sort_by": sort_by,
            "interval": interval,
            "pnl_method": pnl_method,
            "min_trade": min_trade,
            "max_trade": max_trade,
            "min_volume_usd": min_volume_usd,
            "max_volume_usd": max_volume_usd,
            "min_realized_pnl": min_realized_pnl,
            "max_realized_pnl": max_realized_pnl,
            "min_unrealized_pnl": min_unrealized_pnl,
            "max_unrealized_pnl": max_unrealized_pnl,
            "limit": limit,
            "offset": offset,
        }

        request: BirdEyeRequestParams = {
            "params": {k: v for k, v in optional.items() if v is not None},
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.WALLET_LEADERBOARD, **request)

        return cast(dict, response)

    @as_api_args
    def pnl_multiple(
        self,
        *,
        token_address: str,
        wallets: str | list[str],
        pnl_method: Optional[str] = None,
    ) -> dict:
        """Get all-time PnL and trading metrics of each of a list of wallets for one token.

        Chains: solana, ethereum, arbitrum, avalanche, bsc, optimism, polygon, base, zksync, monad, hyperevm, mantle, megaeth, robinhood.

        :param token_address:   The address of the token.
        :param wallets:         Wallet addresses, as a list or a comma-separated string.
        :param pnl_method:      ``net_cash`` (the server default) or ``wac``. ``net_cash`` compares the average sell price with the average buy price over the whole trade history, so a later buy can change the reported PnL. ``wac`` (weighted average cost) prices each sell against the average cost of the position at the time, so later trades don't change PnL already realized.
        """
        params: dict[str, object] = {"token_address": token_address, "wallets": wallets}

        if pnl_method is not None:
            params["pnl_method"] = pnl_method

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.WALLET_PNL_MULTIPLE, **request)

        return cast(dict, response)

    def pnl_chart(
        self,
        *,
        wallet: str,
        position_scope: Optional[str] = None,
        time_from: Optional[str] = None,
        time_to: Optional[str] = None,
        pnl_method: Optional[str] = None,
    ) -> dict:
        """Get a chart of a wallet's realized PnL over time.

        Chains: solana, ethereum, arbitrum, avalanche, bsc, optimism, polygon, base, zksync, monad, hyperevm, mantle, megaeth, robinhood.

        :param wallet:          The address of the wallet.
        :param position_scope:  ``duration_only`` (the server default) computes PnL for each time bucket alone. ``cumulative`` adds up realized PnL from the start time and bases unrealized PnL on the all-time open position.
        :param time_from:       Start time as ``"YYYY-MM-DD HH:mm:ss"``. The server default is 100 days before now. The range from ``time_from`` to ``time_to`` must not exceed 100 days.
        :param time_to:         End time as ``"YYYY-MM-DD HH:mm:ss"``. The server default is now.
        :param pnl_method:      ``net_cash`` (the server default) or ``wac``. ``net_cash`` compares the average sell price with the average buy price over the whole trade history, so a later buy can change the reported PnL. ``wac`` (weighted average cost) prices each sell against the average cost of the position at the time, so later trades don't change PnL already realized.
        """
        params: dict[str, object] = {"wallet": wallet}
        optional = {
            "position_scope": position_scope,
            "time_from": time_from,
            "time_to": time_to,
            "pnl_method": pnl_method,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.WALLET_PNL_CHART, **request)

        return cast(dict, response)

    def pnl_summary(
        self,
        *,
        wallet: str,
        duration: Optional[str] = None,
        position_scope: Optional[str] = None,
        pnl_method: Optional[str] = None,
    ) -> dict:
        """Get a wallet's overall PnL and trading statistics: trade counts, win rate, cash flow, realized and unrealized profit.

        Chains: solana, ethereum, arbitrum, avalanche, bsc, optimism, polygon, base, zksync, monad, hyperevm, mantle, megaeth, robinhood.

        :param wallet:          The address of the wallet.
        :param duration:        Period to aggregate: ``all`` (the server default), ``90d``, ``30d``, ``7d`` or ``24h``.
        :param position_scope:  ``duration_only`` (the server default) computes PnL for each time bucket alone. ``cumulative`` adds up realized PnL from the start time and bases unrealized PnL on the all-time open position.
        :param pnl_method:      ``net_cash`` (the server default) or ``wac``. ``net_cash`` compares the average sell price with the average buy price over the whole trade history, so a later buy can change the reported PnL. ``wac`` (weighted average cost) prices each sell against the average cost of the position at the time, so later trades don't change PnL already realized.
        """
        params: dict[str, object] = {"wallet": wallet}
        optional = {
            "duration": duration,
            "position_scope": position_scope,
            "pnl_method": pnl_method,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.WALLET_PNL_SUMMARY, **request)

        return cast(dict, response)

    def pnl_details(
        self,
        *,
        wallet: str,
        token_addresses: Optional[str | Sequence[str]] = None,
        duration: Optional[str] = None,
        position_scope: Optional[str] = None,
        pnl_method: Optional[str] = None,
        sort_type: Optional[str] = None,
        sort_by: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> dict:
        """Get a wallet's overall PnL and trading statistics, plus PnL and trading details per token.

        Chains: solana, ethereum, arbitrum, avalanche, bsc, optimism, polygon, base, zksync, monad, hyperevm, mantle, megaeth, robinhood.

        :param wallet:          The address of the wallet.
        :param token_addresses: Limit the result to these tokens, as a list or a comma-separated string. All tokens when omitted.
        :param duration:        Period to aggregate: ``all`` (the server default), ``90d``, ``30d``, ``7d`` or ``24h``.
        :param position_scope:  ``duration_only`` (the server default) computes PnL for each time bucket alone. ``cumulative`` adds up realized PnL from the start time and bases unrealized PnL on the all-time open position.
        :param pnl_method:      ``net_cash`` (the server default) or ``wac``. ``net_cash`` compares the average sell price with the average buy price over the whole trade history, so a later buy can change the reported PnL. ``wac`` (weighted average cost) prices each sell against the average cost of the position at the time, so later trades don't change PnL already realized.
        :param sort_type:       ``asc`` or ``desc`` (the server default).
        :param sort_by:         ``last_trade``, the server default.
        :param limit:           1 to 100. The server default is 10.
        :param offset:          0 to 10000.
        """
        optional = {
            "token_addresses": None
            if token_addresses is None
            else as_json_list(token_addresses),
            "duration": duration,
            "position_scope": position_scope,
            "pnl_method": pnl_method,
            "sort_type": sort_type,
            "sort_by": sort_by,
            "limit": limit,
            "offset": offset,
        }
        body: dict[str, object] = {"wallet": wallet}
        body.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"json": body}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.WALLET_PNL_DETAILS, **request
        )

        return cast(dict, response)

    def balance_change(
        self,
        *,
        address: str,
        token_address: Optional[str] = None,
        time_from: Optional[int] = None,
        time_to: Optional[int] = None,
        token_type: Optional[str] = None,
        change_type: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        ui_amount_mode: Optional[str] = None,
    ) -> dict:
        """Get the balance-change history of a wallet.

        Chains: solana, robinhood. On Robinhood, rows sum up block-level balance movements rather than single transfers, and rows marked ``unverified_balance`` are not RPC-certified.

        :param address:         The address of the wallet.
        :param token_address:   Only changes of this token. All tokens when omitted.
        :param time_from:       Start time, as a Unix timestamp in seconds. Give ``time_from`` and ``time_to`` together or not at all.
        :param time_to:         End time, as a Unix timestamp in seconds.
        :param token_type:      ``SOL`` or ``SPL`` on Solana, ``NATIVE`` or ``TOKEN`` on Robinhood. All types when omitted. Sent as ``type``.
        :param change_type:     ``increase`` or ``decrease``. Both when omitted.
        :param offset:          0 to 10000.
        :param limit:           1 to 100. The server default is 20.
        :param ui_amount_mode:  Amount format for Solana scaled UI amount tokens: ``raw`` or ``scaled`` (the server default). Solana only.
        """
        params: dict[str, object] = {"address": address}
        optional = {
            "token_address": token_address,
            "time_from": time_from,
            "time_to": time_to,
            "type": token_type,
            "change_type": change_type,
            "offset": offset,
            "limit": limit,
            "ui_amount_mode": ui_amount_mode,
        }
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.WALLET_BALANCE_CHANGE, **request)

        return cast(dict, response)

    def token_balance_multiple(
        self, *, wallet: str, token_addresses: str | Sequence[str]
    ) -> dict:
        """Get a wallet's balance of each of a list of tokens.

        Chains: solana, robinhood. On Robinhood, ``value`` and ``valuation_price`` are ``null`` when the API can't price the token. A token the wallet doesn't hold may come back as a ``null`` entry, and ``data`` may be ``null`` when it holds none of them.

        :param wallet:          The address of the wallet.
        :param token_addresses: 1 to 500 token addresses, as a list or a comma-separated string.
        """
        request: BirdEyeRequestParams = {
            "json": {"wallet": wallet, "token_addresses": as_json_list(token_addresses)}
        }
        response = self.http.send(
            method="POST",
            path=BirdEyeApiUrls.WALLET_TOKEN_BALANCE_MULTIPLE,
            **request,
        )

        return cast(dict, response)

    def transfer_list(
        self,
        *,
        wallet: str,
        token_address: Optional[str] = None,
        flow: Optional[str] = None,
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
        """Get the transfers of a wallet.

        Chains: solana, robinhood. On Robinhood, page with ``cursor`` only: a page can hold fewer than ``limit`` items, or none, and still return ``next_cursor``, so keep paging until ``next_cursor`` is absent.

        :param wallet:          The address of the wallet.
        :param token_address:   Only transfers of this token.
        :param flow:            ``in`` or ``out``, relative to ``wallet``. Both when omitted.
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
            "token_address": token_address,
            "flow": flow,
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
        body: dict[str, object] = {"wallet": wallet}
        body.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"json": body}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.WALLET_TRANSFER, **request
        )

        return cast(dict, response)

    def transfer_total(
        self,
        *,
        wallet: str,
        token_address: Optional[str] = None,
        flow: Optional[str] = None,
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
        """Get the total number of transfers of a wallet.

        Chains: solana, robinhood.

        :param wallet:          The address of the wallet.
        :param token_address:   Only transfers of this token.
        :param flow:            ``in`` or ``out``, relative to ``wallet``. Both when omitted.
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
            "token_address": token_address,
            "flow": flow,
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
        body: dict[str, object] = {"wallet": wallet}
        body.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"json": body}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.WALLET_TRANSFER_TOTAL, **request
        )

        return cast(dict, response)
