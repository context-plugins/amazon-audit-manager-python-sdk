from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvidenceInsights(SdkBaseModel):
    noncompliant_evidence_count: Optional[int] = Field(default=UNSET, alias="noncompliantEvidenceCount")
    """The number of compliance check evidence that Audit Manager classified as non-compliant. This includes evidence
    that was collected from Security Hub CSPM with a Fail ruling, or collected from Config with a Non-compliant
    ruling."""

    compliant_evidence_count: Optional[int] = Field(default=UNSET, alias="compliantEvidenceCount")
    """The number of compliance check evidence that Audit Manager classified as compliant. This includes evidence that
    was collected from Security Hub CSPM with a Pass ruling, or collected from Config with a Compliant ruling."""

    inconclusive_evidence_count: Optional[int] = Field(default=UNSET, alias="inconclusiveEvidenceCount")
    """The number of evidence that a compliance check ruling isn't available for. Evidence is inconclusive when the
    associated control uses Security Hub CSPM or Config as a data source but you didn't enable those services. This is
    also the case when a control uses a data source that doesn’t support compliance checks (for example, manual
    evidence, API calls, or CloudTrail). If evidence has a compliance check status of not applicable in the console,
    it's classified as inconclusive in EvidenceInsights data."""


class EvidenceInsightsDict(TypedDict):
    noncompliant_evidence_count: NotRequired[int]
    compliant_evidence_count: NotRequired[int]
    inconclusive_evidence_count: NotRequired[int]
