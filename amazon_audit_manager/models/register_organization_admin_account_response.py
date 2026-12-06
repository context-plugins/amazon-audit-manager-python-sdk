from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterOrganizationAdminAccountResponse(SdkBaseModel):
    admin_account_id: Optional[str] = Field(default=UNSET, alias="adminAccountId")
    """The identifier for the delegated administrator account."""

    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    """The identifier for the organization."""


class RegisterOrganizationAdminAccountResponseDict(TypedDict):
    admin_account_id: NotRequired[str]
    organization_id: NotRequired[str]
