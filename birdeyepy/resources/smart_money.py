from collections.abc import Sequence
from typing import Optional, cast

from birdeyepy.utils import (
    BirdEyeApiUrls,
    BirdEyeChainEnum,
    BirdEyeRequestParams,
    IHttp,
    as_json_list,
)


class SmartMoney:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    def token_list(
        self,
        *,
        interval: Optional[str] = None,
        trader_style: Optional[str] = None,
        sort_by: Optional[str] = None,
        sort_type: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Get tokens identified through smart money traders, by trader style and risk appetite.

        Chains: solana (the server default), ethereum, arbitrum, avalanche, bsc, optimism, polygon, base, zksync, monad, hyperevm, mantle, megaeth, robinhood.

        :param interval:        ``30m``, ``1h``, ``4h``, ``12h``, ``1d`` (the server default), ``7d`` or ``30d``.
        :param trader_style:    ``all`` (the server default), ``risk_averse``, ``risk_balancers`` or ``trenchers``.
        :param sort_by:         ``net_flow``, ``smart_traders_no`` (the server default) or ``market_cap``.
        :param sort_type:       ``desc`` (the server default) or ``asc``.
        :param offset:          0 to 10000. The server default is 0; ``offset`` + ``limit`` must be 10000 or less.
        :param limit:           1 to 20. The server default is 20.
        """
        optional = {
            "interval": interval,
            "trader_style": trader_style,
            "sort_by": sort_by,
            "sort_type": sort_type,
            "offset": offset,
            "limit": limit,
        }

        request: BirdEyeRequestParams = {
            "params": {k: v for k, v in optional.items() if v is not None}
        }
        response = self.http.send(path=BirdEyeApiUrls.SMART_MONEY_TOKEN_LIST, **request)

        return cast(dict, response)

    def money_flow(
        self,
        *,
        token_address: str,
        wallet_tags: Optional[str | Sequence[str]] = None,
        frames: Optional[str | Sequence[str]] = None,
        wallets: Optional[str | Sequence[str]] = None,
    ) -> dict:
        """Solana only. Get a token's money flow across time frames, wallet tags and wallets.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param token_address:   The address of the token.
        :param wallet_tags:     ``all``, ``smart_money``, ``kol`` or ``whales``, as a list or a comma-separated string. The server default is ``["smart_money"]``. ``all`` takes every tag and counts a wallet in several tags once.
        :param frames:          Up to 8 intervals, as a list or a comma-separated string: minutes from ``1m`` to ``1440m``; seconds in multiples of 5 from ``5s`` to ``3600s``; or hours ``1h``, ``2h``, ``4h``, ``8h``, ``24h``.
        :param wallets:         Up to 50 wallet addresses, as a list or a comma-separated string.
        """
        body: dict[str, object] = {"token_address": token_address}
        optional = {"wallet_tags": wallet_tags, "frames": frames, "wallets": wallets}
        body.update({k: as_json_list(v) for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {
            "json": body,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.DEFI_V3_TOKEN_MONEY_FLOW, **request
        )

        return cast(dict, response)
