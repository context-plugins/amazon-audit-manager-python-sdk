from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountRegisterAccountRequest(SdkBaseModel):
    kms_key: Optional[str] = Field(default=UNSET, alias="kmsKey")
    """The KMS key details."""

    delegated_admin_account: Optional[str] = Field(default=UNSET, alias="delegatedAdminAccount")
    """The delegated administrator account for Audit Manager."""


class AccountRegisterAccountRequestDict(TypedDict):
    kms_key: NotRequired[str]
    delegated_admin_account: NotRequired[str]
