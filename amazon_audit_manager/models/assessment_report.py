from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_audit_manager_reports_api import StatusAwsAuditManagerReportsApiOrStr


class AssessmentReport(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the assessment report."""

    name: Optional[str] = UNSET
    """The name that's given to the assessment report."""

    description: Optional[str] = UNSET
    """The description of the specified assessment report."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The identifier for the specified Amazon Web Services account."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="assessmentId")
    """The identifier for the specified assessment."""

    assessment_name: Optional[str] = Field(default=UNSET, alias="assessmentName")
    """The name of the associated assessment."""

    author: Optional[str] = UNSET
    """The name of the user who created the assessment report."""

    status: Optional[StatusAwsAuditManagerReportsApiOrStr] = UNSET
    """The current status of the specified assessment report."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Specifies when the assessment report was created."""


class AssessmentReportDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    aws_account_id: NotRequired[str]
    assessment_id: NotRequired[str]
    assessment_name: NotRequired[str]
    author: NotRequired[str]
    status: NotRequired[StatusAwsAuditManagerReportsApiOrStr]
    creation_time: NotRequired[RFC3339DateTime]
