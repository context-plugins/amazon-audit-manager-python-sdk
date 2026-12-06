from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_audit_manager_assessmentframeworksharerequests_api import (
    StatusAwsAuditManagerAssessmentframeworksharerequestsApiOrStr,
)


class AssessmentFrameworkShareRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the share request."""

    framework_id: Optional[str] = Field(default=UNSET, alias="frameworkId")
    """The unique identifier for the shared custom framework."""

    framework_name: Optional[str] = Field(default=UNSET, alias="frameworkName")
    """The name of the custom framework that the share request is for."""

    framework_description: Optional[str] = Field(default=UNSET, alias="frameworkDescription")
    """The description of the shared custom framework."""

    status: Optional[StatusAwsAuditManagerAssessmentframeworksharerequestsApiOrStr] = UNSET
    """The status of the share request."""

    source_account: Optional[str] = Field(default=UNSET, alias="sourceAccount")
    """The Amazon Web Services account of the sender."""

    destination_account: Optional[str] = Field(default=UNSET, alias="destinationAccount")
    """The Amazon Web Services account of the recipient."""

    destination_region: Optional[str] = Field(default=UNSET, alias="destinationRegion")
    """The Amazon Web Services Region of the recipient."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationTime")
    """The time when the share request expires."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time when the share request was created."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """Specifies when the share request was last updated."""

    comment: Optional[str] = UNSET
    """An optional comment from the sender about the share request."""

    standard_controls_count: Optional[int] = Field(default=UNSET, alias="standardControlsCount")
    """The number of standard controls that are part of the shared custom framework."""

    custom_controls_count: Optional[int] = Field(default=UNSET, alias="customControlsCount")
    """The number of custom controls that are part of the shared custom framework."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The compliance type that the shared custom framework supports, such as CIS or HIPAA."""


class AssessmentFrameworkShareRequestDict(TypedDict):
    id: NotRequired[str]
    framework_id: NotRequired[str]
    framework_name: NotRequired[str]
    framework_description: NotRequired[str]
    status: NotRequired[StatusAwsAuditManagerAssessmentframeworksharerequestsApiOrStr]
    source_account: NotRequired[str]
    destination_account: NotRequired[str]
    destination_region: NotRequired[str]
    expiration_time: NotRequired[RFC3339DateTime]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated: NotRequired[RFC3339DateTime]
    comment: NotRequired[str]
    standard_controls_count: NotRequired[int]
    custom_controls_count: NotRequired[int]
    compliance_type: NotRequired[str]
