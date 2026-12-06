from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountDeregisterOrganizationAdminAccountRequest(SdkBaseModel):
    admin_account_id: Optional[str] = Field(default=UNSET, alias="adminAccountId")
    """The identifier for the administrator account."""


class AccountDeregisterOrganizationAdminAccountRequestDict(TypedDict):
    admin_account_id: NotRequired[str]
