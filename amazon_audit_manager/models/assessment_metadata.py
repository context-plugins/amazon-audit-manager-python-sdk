from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .assessment_reports_destination import AssessmentReportsDestination, AssessmentReportsDestinationDict
from .delegation import Delegation, DelegationDict
from .enums.status_aws_audit_manager_assessments_api import StatusAwsAuditManagerAssessmentsApiOrStr
from .role import Role, RoleDict
from .scope import Scope, ScopeDict


class AssessmentMetadata(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the assessment."""

    id: Optional[str] = UNSET
    """The unique identifier for the assessment."""

    description: Optional[str] = UNSET
    """The description of the assessment."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The name of the compliance standard that's related to the assessment, such as PCI-DSS."""

    status: Optional[StatusAwsAuditManagerAssessmentsApiOrStr] = UNSET
    """The overall status of the assessment."""

    assessment_reports_destination: Optional[AssessmentReportsDestination] = Field(
        default=UNSET, alias="assessmentReportsDestination"
    )
    scope: Optional[Scope] = UNSET
    roles: Optional[list[Role]] = UNSET
    """The roles that are associated with the assessment."""

    delegations: Optional[list[Delegation]] = UNSET
    """The delegations that are associated with the assessment."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Specifies when the assessment was created."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The time of the most recent update."""


class AssessmentMetadataDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    description: NotRequired[str]
    compliance_type: NotRequired[str]
    status: NotRequired[StatusAwsAuditManagerAssessmentsApiOrStr]
    assessment_reports_destination: NotRequired[AssessmentReportsDestinationDict]
    scope: NotRequired[ScopeDict]
    roles: NotRequired[list[RoleDict]]
    delegations: NotRequired[list[DelegationDict]]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated: NotRequired[RFC3339DateTime]
