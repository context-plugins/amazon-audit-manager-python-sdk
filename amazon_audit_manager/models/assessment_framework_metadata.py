from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_aws_audit_manager_frameworks_api import TypeAwsAuditManagerFrameworksApiOrStr


class AssessmentFrameworkMetadata(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the framework."""

    id: Optional[str] = UNSET
    """The unique identifier for the framework."""

    type_: Optional[TypeAwsAuditManagerFrameworksApiOrStr] = Field(default=UNSET, alias="type")
    """The framework type, such as a standard framework or a custom framework."""

    name: Optional[str] = UNSET
    """The name of the framework."""

    description: Optional[str] = UNSET
    """The description of the framework."""

    logo: Optional[str] = UNSET
    """The logo that's associated with the framework."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The compliance type that the new custom framework supports, such as CIS or HIPAA."""

    controls_count: Optional[int] = Field(default=UNSET, alias="controlsCount")
    """The number of controls that are associated with the framework."""

    control_sets_count: Optional[int] = Field(default=UNSET, alias="controlSetsCount")
    """The number of control sets that are associated with the framework."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when the framework was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time when the framework was most recently updated."""


class AssessmentFrameworkMetadataDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    type_: NotRequired[TypeAwsAuditManagerFrameworksApiOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    logo: NotRequired[str]
    compliance_type: NotRequired[str]
    controls_count: NotRequired[int]
    control_sets_count: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
