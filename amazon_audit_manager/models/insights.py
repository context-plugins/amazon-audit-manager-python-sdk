from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Insights(SdkBaseModel):
    active_assessments_count: Optional[int] = Field(default=UNSET, alias="activeAssessmentsCount")
    """The number of active assessments in Audit Manager."""

    noncompliant_evidence_count: Optional[int] = Field(default=UNSET, alias="noncompliantEvidenceCount")
    """The number of compliance check evidence that Audit Manager classified as non-compliant on the lastUpdated date.
    This includes evidence that was collected from Security Hub CSPM with a Fail ruling, or collected from Config with a
    Non-compliant ruling."""

    compliant_evidence_count: Optional[int] = Field(default=UNSET, alias="compliantEvidenceCount")
    """The number of compliance check evidence that Audit Manager classified as compliant on the lastUpdated date. This
    includes evidence that was collected from Security Hub CSPM with a Pass ruling, or collected from Config with a
    Compliant ruling."""

    inconclusive_evidence_count: Optional[int] = Field(default=UNSET, alias="inconclusiveEvidenceCount")
    """The number of evidence without a compliance check ruling. Evidence is inconclusive when the associated control
    uses Security Hub CSPM or Config as a data source but you didn't enable those services. This is also the case when a
    control uses a data source that doesn’t support compliance checks (for example: manual evidence, API calls, or
    CloudTrail). If evidence has a compliance check status of not applicable, it's classed as inconclusive in Insights
    data."""

    assessment_controls_count_by_noncompliant_evidence: Optional[int] = Field(
        default=UNSET, alias="assessmentControlsCountByNoncompliantEvidence"
    )
    """The number of assessment controls that collected non-compliant evidence on the lastUpdated date."""

    total_assessment_controls_count: Optional[int] = Field(default=UNSET, alias="totalAssessmentControlsCount")
    """The total number of controls across all active assessments."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The time when the cross-assessment insights were last updated."""


class InsightsDict(TypedDict):
    active_assessments_count: NotRequired[int]
    noncompliant_evidence_count: NotRequired[int]
    compliant_evidence_count: NotRequired[int]
    inconclusive_evidence_count: NotRequired[int]
    assessment_controls_count_by_noncompliant_evidence: NotRequired[int]
    total_assessment_controls_count: NotRequired[int]
    last_updated: NotRequired[RFC3339DateTime]
