from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_register_account_response import StatusRegisterAccountResponseOrStr


class RegisterAccountResponse(SdkBaseModel):
    status: Optional[StatusRegisterAccountResponseOrStr] = UNSET
    """The status of the account registration request."""


class RegisterAccountResponseDict(TypedDict):
    status: NotRequired[StatusRegisterAccountResponseOrStr]
