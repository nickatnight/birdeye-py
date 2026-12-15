from .defi import DeFi
from .identity import Identity
from .market import Market
from .pair import Pair
from .search import Search
from .token import Token
from .trader import Trader
from .utils import Utils
from .wallet import Wallet


RESOURCE_MAP = {
    "defi": DeFi,
    "token": Token,
    "trader": Trader,
    "wallet": Wallet,
    "pair": Pair,
    "search": Search,
    "utils": Utils,
    "identity": Identity,
    "market": Market,
}
