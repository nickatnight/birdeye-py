from collections.abc import Sequence
from typing import Optional, cast

from birdeyepy.utils import BirdEyeApiUrls, BirdEyeRequestParams, IHttp, as_json_list


class Identity:
    def __init__(self, http: IHttp) -> None:
        self.http = http

    def single(self, *, address: str) -> dict:
        """Resolve one address to its identity: type, named entity, label, category, tags and, for wallets, a preview of the ``.sol`` domains it owns.

        :param address:     A Solana wallet address, or a ``.sol`` domain that resolves to its owner.
        """
        request: BirdEyeRequestParams = {"params": {"address": address}}
        response = self.http.send(path=BirdEyeApiUrls.IDENTITY_SINGLE, **request)

        return cast(dict, response)

    def multiple(self, *, addresses: str | Sequence[str]) -> dict:
        """Resolve many addresses to their identities in one request. Addresses with no identity are left out of the result.

        :param addresses:   1 to 100 wallet addresses or ``.sol`` domains, as a list or a comma-separated string. The server removes duplicates.
        """
        request: BirdEyeRequestParams = {"json": {"addresses": as_json_list(addresses)}}
        response = self.http.send(
            method="POST", path=BirdEyeApiUrls.IDENTITY_MULTIPLE, **request
        )

        return cast(dict, response)

    def domains(
        self,
        *,
        address: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> dict:
        """Get the full, paginated list of ``.sol`` domains a wallet owns, shortest first, then alphabetical.

        :param address:     The address of the wallet.
        :param offset:      Number of domains to skip. The server default is 0.
        :param limit:       1 to 100. The server default is 50.
        """
        params: dict[str, object] = {"address": address}
        optional = {"offset": offset, "limit": limit}
        params.update({k: v for k, v in optional.items() if v is not None})

        request: BirdEyeRequestParams = {"params": params}
        response = self.http.send(path=BirdEyeApiUrls.IDENTITY_DOMAINS, **request)

        return cast(dict, response)
