from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_get_account_status_response import StatusGetAccountStatusResponseOrStr


class GetAccountStatusResponse(SdkBaseModel):
    status: Optional[StatusGetAccountStatusResponseOrStr] = UNSET
    """The status of the Amazon Web Services account."""


class GetAccountStatusResponseDict(TypedDict):
    status: NotRequired[StatusGetAccountStatusResponseOrStr]
