from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_reports_destination import AssessmentReportsDestination, AssessmentReportsDestinationDict
from .default_export_destination import DefaultExportDestination, DefaultExportDestinationDict
from .deregistration_policy import DeregistrationPolicy, DeregistrationPolicyDict
from .evidence_finder_enablement import EvidenceFinderEnablement, EvidenceFinderEnablementDict
from .role import Role, RoleDict


class Settings(SdkBaseModel):
    is_aws_org_enabled: Optional[bool] = Field(default=UNSET, alias="isAwsOrgEnabled")
    """Specifies whether Organizations is enabled."""

    sns_topic: Optional[str] = Field(default=UNSET, alias="snsTopic")
    """The designated Amazon Simple Notification Service (Amazon SNS) topic."""

    default_assessment_reports_destination: Optional[AssessmentReportsDestination] = Field(
        default=UNSET, alias="defaultAssessmentReportsDestination"
    )
    default_process_owners: Optional[list[Role]] = Field(default=UNSET, alias="defaultProcessOwners")
    """The designated default audit owners."""

    kms_key: Optional[str] = Field(default=UNSET, alias="kmsKey")
    """The KMS key details."""

    evidence_finder_enablement: Optional[EvidenceFinderEnablement] = Field(
        default=UNSET, alias="evidenceFinderEnablement"
    )
    deregistration_policy: Optional[DeregistrationPolicy] = Field(default=UNSET, alias="deregistrationPolicy")
    default_export_destination: Optional[DefaultExportDestination] = Field(
        default=UNSET, alias="defaultExportDestination"
    )


class SettingsDict(TypedDict):
    is_aws_org_enabled: NotRequired[bool]
    sns_topic: NotRequired[str]
    default_assessment_reports_destination: NotRequired[AssessmentReportsDestinationDict]
    default_process_owners: NotRequired[list[RoleDict]]
    kms_key: NotRequired[str]
    evidence_finder_enablement: NotRequired[EvidenceFinderEnablementDict]
    deregistration_policy: NotRequired[DeregistrationPolicyDict]
    default_export_destination: NotRequired[DefaultExportDestinationDict]
