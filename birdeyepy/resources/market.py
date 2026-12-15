from typing import Optional, cast

from birdeyepy.utils import (
    BirdEyeApiUrls,
    BirdEyeChainEnum,
    BirdEyeRequestParams,
    IHttp,
    as_api_args,
)


class Market:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    def blockchain_metrics(
        self,
        *,
        time_frame: Optional[str] = None,
        time: Optional[int] = None,
        direction: Optional[str] = None,
        count: Optional[int] = None,
    ) -> dict:
        """Solana only. Get trading volume, trade count, active trading tokens and stablecoin market cap of the chain, one record per time frame.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param time_frame:  ``1D``, the only value and the server default.
        :param time:        Reference time, as a Unix timestamp in seconds. The server default is now.
        :param direction:   ``backward`` (the server default) or ``forward``, relative to ``time``.
        :param count:       Number of records, 1 to 10. The server default is 10.
        """
        optional = {
            "time_frame": time_frame,
            "time": time,
            "direction": direction,
            "count": count,
        }

        request: BirdEyeRequestParams = {
            "params": {k: v for k, v in optional.items() if v is not None},
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(
            path=BirdEyeApiUrls.MARKET_BLOCKCHAIN_METRICS, **request
        )

        return cast(dict, response)

    @as_api_args
    def protocol_coverage(
        self,
        *,
        protocol_type: Optional[str] = None,
        chains: Optional[str | list[str]] = None,
    ) -> dict:
        """Get the protocols Birdeye indexes, such as DEXs and launchpads, per chain.

        :param protocol_type:   ``all`` (the server default), ``dex`` or ``launchpad``. Sent as ``type``.
        :param chains:          Chains to cover, as a list or a comma-separated string, sent as the ``x-chains`` header. No ``x-chains`` header is sent when omitted. Values: solana, ethereum, bsc, base, robinhood, sui, mantle, hyperevm, arbitrum, avalanche, optimism, polygon, zksync, monad, megaeth.
        """
        params = {"type": protocol_type} if protocol_type is not None else {}
        request: BirdEyeRequestParams = {"params": params}

        if chains is not None:
            request["headers"] = {"x-chains": chains}

        response = self.http.send(
            path=BirdEyeApiUrls.MARKET_PROTOCOL_COVERAGE, **request
        )

        return cast(dict, response)

    def stablecoin_list(
        self, *, min_circulating_supply: Optional[float] = None
    ) -> dict:
        """Solana only. Get the stablecoins Birdeye indexes.

        Always sends ``x-chain: solana``, whatever chain the client was built with.

        :param min_circulating_supply:  Keep only stablecoins whose circulating supply is at or above this value.
        """
        params = (
            {"min_circulating_supply": min_circulating_supply}
            if min_circulating_supply is not None
            else {}
        )
        request: BirdEyeRequestParams = {
            "params": params,
            "headers": {"x-chain": BirdEyeChainEnum.SOLANA},
        }
        response = self.http.send(path=BirdEyeApiUrls.MARKET_STABLECOIN_LIST, **request)

        return cast(dict, response)
