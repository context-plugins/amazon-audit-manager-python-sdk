from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource import Resource, ResourceDict


class Evidence(SdkBaseModel):
    data_source: Optional[str] = Field(default=UNSET, alias="dataSource")
    """The data source where the evidence was collected from."""

    evidence_aws_account_id: Optional[str] = Field(default=UNSET, alias="evidenceAwsAccountId")
    """The identifier for the Amazon Web Services account."""

    time: Optional[RFC3339DateTime] = UNSET
    """The timestamp that represents when the evidence was collected."""

    event_source: Optional[str] = Field(default=UNSET, alias="eventSource")
    """The Amazon Web Services service that the evidence is collected from."""

    event_name: Optional[str] = Field(default=UNSET, alias="eventName")
    """The name of the evidence event."""

    evidence_by_type: Optional[str] = Field(default=UNSET, alias="evidenceByType")
    """The type of automated evidence."""

    resources_included: Optional[list[Resource]] = Field(default=UNSET, alias="resourcesIncluded")
    """The list of resources that are assessed to generate the evidence."""

    attributes: Optional[dict[str, str]] = UNSET
    """The names and values that are used by the evidence event. This includes an attribute name (such as
    allowUsersToChangePassword) and value (such as true or false)."""

    iam_id: Optional[str] = Field(default=UNSET, alias="iamId")
    """The unique identifier for the user or role that's associated with the evidence."""

    compliance_check: Optional[str] = Field(default=UNSET, alias="complianceCheck")
    """The evaluation status for automated evidence that falls under the compliance check category. Audit Manager
    classes evidence as non-compliant if Security Hub CSPM reports a Fail result, or if Config reports a Non-compliant
    result. Audit Manager classes evidence as compliant if Security Hub CSPM reports a Pass result, or if Config reports
    a Compliant result. If a compliance check isn't available or applicable, then no compliance evaluation can be made
    for that evidence. This is the case if the evidence uses Config or Security Hub CSPM as the underlying data source
    type, but those services aren't"""

    aws_organization: Optional[str] = Field(default=UNSET, alias="awsOrganization")
    """The Amazon Web Services account that the evidence is collected from, and its organization path."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The identifier for the Amazon Web Services account."""

    evidence_folder_id: Optional[str] = Field(default=UNSET, alias="evidenceFolderId")
    """The identifier for the folder that the evidence is stored in."""

    id: Optional[str] = UNSET
    """The identifier for the evidence."""

    assessment_report_selection: Optional[str] = Field(default=UNSET, alias="assessmentReportSelection")
    """Specifies whether the evidence is included in the assessment report."""


class EvidenceDict(TypedDict):
    data_source: NotRequired[str]
    evidence_aws_account_id: NotRequired[str]
    time: NotRequired[RFC3339DateTime]
    event_source: NotRequired[str]
    event_name: NotRequired[str]
    evidence_by_type: NotRequired[str]
    resources_included: NotRequired[list[ResourceDict]]
    attributes: NotRequired[dict[str, str]]
    iam_id: NotRequired[str]
    compliance_check: NotRequired[str]
    aws_organization: NotRequired[str]
    aws_account_id: NotRequired[str]
    evidence_folder_id: NotRequired[str]
    id: NotRequired[str]
    assessment_report_selection: NotRequired[str]
