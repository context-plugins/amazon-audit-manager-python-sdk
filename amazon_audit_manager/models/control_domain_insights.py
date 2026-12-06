from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .evidence_insights import EvidenceInsights, EvidenceInsightsDict


class ControlDomainInsights(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the control domain."""

    id: Optional[str] = UNSET
    """The unique identifier for the control domain. Audit Manager supports the control domains that are provided by
    Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see
    ListDomains in the Amazon Web Services Control Catalog API Reference."""

    controls_count_by_noncompliant_evidence: Optional[int] = Field(
        default=UNSET, alias="controlsCountByNoncompliantEvidence"
    )
    """The number of controls in the control domain that collected non-compliant evidence on the lastUpdated date."""

    total_controls_count: Optional[int] = Field(default=UNSET, alias="totalControlsCount")
    """The total number of controls in the control domain."""

    evidence_insights: Optional[EvidenceInsights] = Field(default=UNSET, alias="evidenceInsights")
    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The time when the control domain insights were last updated."""


class ControlDomainInsightsDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    controls_count_by_noncompliant_evidence: NotRequired[int]
    total_controls_count: NotRequired[int]
    evidence_insights: NotRequired[EvidenceInsightsDict]
    last_updated: NotRequired[RFC3339DateTime]
