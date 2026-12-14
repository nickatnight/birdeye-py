from typing import Optional, cast

from birdeyepy.utils import (
    BirdEyeApiUrls,
    BirdEyeChainEnum,
    BirdEyeRequestParams,
    IHttp,
    as_api_args,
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
            Birdeye deprecated this endpoint and replaced it with ``wallet/v2/current-net-worth``. This client doesn't wrap the replacement yet.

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
