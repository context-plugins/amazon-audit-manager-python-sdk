from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class DeregisterAccountResponse(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """The registration status of the account."""


class DeregisterAccountResponseDict(TypedDict):
    status: NotRequired[StatusOrStr]
