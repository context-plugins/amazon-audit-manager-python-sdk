from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InsightsByAssessment(SdkBaseModel):
    noncompliant_evidence_count: Optional[int] = Field(default=UNSET, alias="noncompliantEvidenceCount")
    """The number of compliance check evidence that Audit Manager classified as non-compliant. This includes evidence
    that was collected from Security Hub CSPM with a Fail ruling, or collected from Config with a Non-compliant
    ruling."""

    compliant_evidence_count: Optional[int] = Field(default=UNSET, alias="compliantEvidenceCount")
    """The number of compliance check evidence that Audit Manager classified as compliant. This includes evidence that
    was collected from Security Hub CSPM with a Pass ruling, or collected from Config with a Compliant ruling."""

    inconclusive_evidence_count: Optional[int] = Field(default=UNSET, alias="inconclusiveEvidenceCount")
    """The amount of evidence without a compliance check ruling. Evidence is inconclusive if the associated control uses
    Security Hub CSPM or Config as a data source and you didn't enable those services. This is also the case if a
    control uses a data source that doesn’t support compliance checks (for example, manual evidence, API calls, or
    CloudTrail). If evidence has a compliance check status of not applicable, it's classified as inconclusive in
    InsightsByAssessment data."""

    assessment_controls_count_by_noncompliant_evidence: Optional[int] = Field(
        default=UNSET, alias="assessmentControlsCountByNoncompliantEvidence"
    )
    """The number of assessment controls that collected non-compliant evidence on the lastUpdated date."""

    total_assessment_controls_count: Optional[int] = Field(default=UNSET, alias="totalAssessmentControlsCount")
    """The total number of controls in the assessment."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The time when the assessment insights were last updated."""


class InsightsByAssessmentDict(TypedDict):
    noncompliant_evidence_count: NotRequired[int]
    compliant_evidence_count: NotRequired[int]
    inconclusive_evidence_count: NotRequired[int]
    assessment_controls_count_by_noncompliant_evidence: NotRequired[int]
    total_assessment_controls_count: NotRequired[int]
    last_updated: NotRequired[RFC3339DateTime]
