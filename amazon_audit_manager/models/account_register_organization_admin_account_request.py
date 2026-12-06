from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccountRegisterOrganizationAdminAccountRequest(SdkBaseModel):
    admin_account_id: str = Field(alias="adminAccountId")
    """The identifier for the delegated administrator account."""


class AccountRegisterOrganizationAdminAccountRequestDict(TypedDict):
    admin_account_id: str
