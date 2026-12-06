from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role_type import RoleTypeOrStr


class CreateDelegationRequest(SdkBaseModel):
    comment: Optional[str] = UNSET
    """A comment that's related to the delegation request."""

    control_set_id: Optional[str] = Field(default=UNSET, alias="controlSetId")
    """The unique identifier for the control set."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role."""

    role_type: Optional[RoleTypeOrStr] = Field(default=UNSET, alias="roleType")
    """The type of customer persona. In CreateAssessment, roleType can only be PROCESS_OWNER. In UpdateSettings,
    roleType can only be PROCESS_OWNER. In BatchCreateDelegationByAssessment, roleType can only be RESOURCE_OWNER."""


class CreateDelegationRequestDict(TypedDict):
    comment: NotRequired[str]
    control_set_id: NotRequired[str]
    role_arn: NotRequired[str]
    role_type: NotRequired[RoleTypeOrStr]
