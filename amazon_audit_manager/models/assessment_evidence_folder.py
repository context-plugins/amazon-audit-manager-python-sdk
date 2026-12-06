from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AssessmentEvidenceFolder(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the evidence folder."""

    date: Optional[RFC3339DateTime] = UNSET
    """The date when the first evidence was added to the evidence folder."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="assessmentId")
    """The identifier for the assessment."""

    control_set_id: Optional[str] = Field(default=UNSET, alias="controlSetId")
    """The identifier for the control set."""

    control_id: Optional[str] = Field(default=UNSET, alias="controlId")
    """The unique identifier for the control."""

    id: Optional[str] = UNSET
    """The identifier for the folder that the evidence is stored in."""

    data_source: Optional[str] = Field(default=UNSET, alias="dataSource")
    """The Amazon Web Services service that the evidence was collected from."""

    author: Optional[str] = UNSET
    """The name of the user who created the evidence folder."""

    total_evidence: Optional[int] = Field(default=UNSET, alias="totalEvidence")
    """The total amount of evidence in the evidence folder."""

    assessment_report_selection_count: Optional[int] = Field(default=UNSET, alias="assessmentReportSelectionCount")
    """The total count of evidence that's included in the assessment report."""

    control_name: Optional[str] = Field(default=UNSET, alias="controlName")
    """The name of the control."""

    evidence_resources_included_count: Optional[int] = Field(default=UNSET, alias="evidenceResourcesIncludedCount")
    """The amount of evidence that's included in the evidence folder."""

    evidence_by_type_configuration_data_count: Optional[int] = Field(
        default=UNSET, alias="evidenceByTypeConfigurationDataCount"
    )
    """The number of evidence that falls under the configuration data category. This evidence is collected from
    configuration snapshots of other Amazon Web Services services such as Amazon EC2, Amazon S3, or IAM."""

    evidence_by_type_manual_count: Optional[int] = Field(default=UNSET, alias="evidenceByTypeManualCount")
    """The number of evidence that falls under the manual category. This evidence is imported manually."""

    evidence_by_type_compliance_check_count: Optional[int] = Field(
        default=UNSET, alias="evidenceByTypeComplianceCheckCount"
    )
    """The number of evidence that falls under the compliance check category. This evidence is collected from Config or
    Security Hub CSPM."""

    evidence_by_type_compliance_check_issues_count: Optional[int] = Field(
        default=UNSET, alias="evidenceByTypeComplianceCheckIssuesCount"
    )
    """The total number of issues that were reported directly from Security Hub CSPM, Config, or both."""

    evidence_by_type_user_activity_count: Optional[int] = Field(default=UNSET, alias="evidenceByTypeUserActivityCount")
    """The number of evidence that falls under the user activity category. This evidence is collected from CloudTrail
    logs."""

    evidence_aws_service_source_count: Optional[int] = Field(default=UNSET, alias="evidenceAwsServiceSourceCount")
    """The total number of Amazon Web Services resources that were assessed to generate the evidence."""


class AssessmentEvidenceFolderDict(TypedDict):
    name: NotRequired[str]
    date: NotRequired[RFC3339DateTime]
    assessment_id: NotRequired[str]
    control_set_id: NotRequired[str]
    control_id: NotRequired[str]
    id: NotRequired[str]
    data_source: NotRequired[str]
    author: NotRequired[str]
    total_evidence: NotRequired[int]
    assessment_report_selection_count: NotRequired[int]
    control_name: NotRequired[str]
    evidence_resources_included_count: NotRequired[int]
    evidence_by_type_configuration_data_count: NotRequired[int]
    evidence_by_type_manual_count: NotRequired[int]
    evidence_by_type_compliance_check_count: NotRequired[int]
    evidence_by_type_compliance_check_issues_count: NotRequired[int]
    evidence_by_type_user_activity_count: NotRequired[int]
    evidence_aws_service_source_count: NotRequired[int]
