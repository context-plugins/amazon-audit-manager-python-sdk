from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_reports_destination import AssessmentReportsDestination, AssessmentReportsDestinationDict
from .default_export_destination import DefaultExportDestination, DefaultExportDestinationDict
from .deregistration_policy import DeregistrationPolicy, DeregistrationPolicyDict
from .role import Role, RoleDict


class SettingsRequest(SdkBaseModel):
    sns_topic: Optional[str] = Field(default=UNSET, alias="snsTopic")
    """The Amazon Simple Notification Service (Amazon SNS) topic that Audit Manager sends notifications to."""

    default_assessment_reports_destination: Optional[AssessmentReportsDestination] = Field(
        default=UNSET, alias="defaultAssessmentReportsDestination"
    )
    default_process_owners: Optional[list[Role]] = Field(default=UNSET, alias="defaultProcessOwners")
    """A list of the default audit owners."""

    kms_key: Optional[str] = Field(default=UNSET, alias="kmsKey")
    """The KMS key details."""

    evidence_finder_enabled: Optional[bool] = Field(default=UNSET, alias="evidenceFinderEnabled")
    """Specifies whether the evidence finder feature is enabled. Change this attribute to enable or disable evidence
    finder. When you use this attribute to disable evidence finder, Audit Manager deletes the event data store that’s
    used to query your evidence data. As a result, you can’t re-enable evidence finder and use the feature again. Your
    only alternative is to deregister and then re-register Audit Manager."""

    deregistration_policy: Optional[DeregistrationPolicy] = Field(default=UNSET, alias="deregistrationPolicy")
    default_export_destination: Optional[DefaultExportDestination] = Field(
        default=UNSET, alias="defaultExportDestination"
    )


class SettingsRequestDict(TypedDict):
    sns_topic: NotRequired[str]
    default_assessment_reports_destination: NotRequired[AssessmentReportsDestinationDict]
    default_process_owners: NotRequired[list[RoleDict]]
    kms_key: NotRequired[str]
    evidence_finder_enabled: NotRequired[bool]
    deregistration_policy: NotRequired[DeregistrationPolicyDict]
    default_export_destination: NotRequired[DefaultExportDestinationDict]
