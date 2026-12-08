from typing import Optional, cast

from birdeyepy.utils import (
    BirdEyeApiUrls,
    BirdEyeChainEnum,
    BirdEyeRequestParams,
    IHttp,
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
