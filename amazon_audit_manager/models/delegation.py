from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.role_type import RoleTypeOrStr
from .enums.status_delegation import StatusDelegationOrStr


class Delegation(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the delegation."""

    assessment_name: Optional[str] = Field(default=UNSET, alias="assessmentName")
    """The name of the assessment that's associated with the delegation."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="assessmentId")
    """The identifier for the assessment that's associated with the delegation."""

    status: Optional[StatusDelegationOrStr] = UNSET
    """The status of the delegation."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role."""

    role_type: Optional[RoleTypeOrStr] = Field(default=UNSET, alias="roleType")
    """The type of customer persona. In CreateAssessment, roleType can only be PROCESS_OWNER. In UpdateSettings,
    roleType can only be PROCESS_OWNER. In BatchCreateDelegationByAssessment, roleType can only be RESOURCE_OWNER."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Specifies when the delegation was created."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """Specifies when the delegation was last updated."""

    control_set_id: Optional[str] = Field(default=UNSET, alias="controlSetId")
    """The identifier for the control set that's associated with the delegation."""

    comment: Optional[str] = UNSET
    """The comment that's related to the delegation."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user or role that created the delegation."""


class DelegationDict(TypedDict):
    id: NotRequired[str]
    assessment_name: NotRequired[str]
    assessment_id: NotRequired[str]
    status: NotRequired[StatusDelegationOrStr]
    role_arn: NotRequired[str]
    role_type: NotRequired[RoleTypeOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated: NotRequired[RFC3339DateTime]
    control_set_id: NotRequired[str]
    comment: NotRequired[str]
    created_by: NotRequired[str]
