from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_delegation_metadata import StatusDelegationMetadataOrStr


class DelegationMetadata(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the delegation."""

    assessment_name: Optional[str] = Field(default=UNSET, alias="assessmentName")
    """The name of the associated assessment."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="assessmentId")
    """The unique identifier for the assessment."""

    status: Optional[StatusDelegationMetadataOrStr] = UNSET
    """The current status of the delegation."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Specifies when the delegation was created."""

    control_set_name: Optional[str] = Field(default=UNSET, alias="controlSetName")
    """Specifies the name of the control set that was delegated for review."""


class DelegationMetadataDict(TypedDict):
    id: NotRequired[str]
    assessment_name: NotRequired[str]
    assessment_id: NotRequired[str]
    status: NotRequired[StatusDelegationMetadataOrStr]
    role_arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    control_set_name: NotRequired[str]
