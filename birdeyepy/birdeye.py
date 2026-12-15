from birdeyepy.resources import RESOURCE_MAP
from birdeyepy.resources.defi import DeFi
from birdeyepy.resources.identity import Identity
from birdeyepy.resources.market import Market
from birdeyepy.resources.pair import Pair
from birdeyepy.resources.search import Search
from birdeyepy.resources.smart_money import SmartMoney
from birdeyepy.resources.token import Token
from birdeyepy.resources.trader import Trader
from birdeyepy.resources.utils import Utils
from birdeyepy.resources.wallet import Wallet
from birdeyepy.utils import (
    BASE_BIRD_EYE_API_URL,
    BirdEyeChainEnum,
    BirdEyeClientError,
    RequestsClient,
)


__version__ = "0.0.16"


class BirdEye:
    """API Client for BirdEye

    :param api_key:         Your Birdeye API key. See https://data.birdeye.so/docs/authentication
    :param chain:           The chain to use. Defaults to 'solana'
    """

    defi: DeFi
    token: Token
    trader: Trader
    wallet: Wallet
    pair: Pair
    search: Search
    utils: Utils
    identity: Identity
    market: Market
    smart_money: SmartMoney

    def __init__(self, api_key: str, chain: str = BirdEyeChainEnum.SOLANA) -> None:
        if chain not in BirdEyeChainEnum.all():
            raise BirdEyeClientError(f"Invalid chain: {chain}")

        _http = RequestsClient(
            base_url=BASE_BIRD_EYE_API_URL,
            headers={
                "x-chain": chain,
                "X-API-KEY": api_key,
                "User-Agent": f"birdeyepy/v{__version__}",
            },
        )

        for resource_name, resource_class in RESOURCE_MAP.items():
            setattr(self, resource_name, resource_class(http=_http))
