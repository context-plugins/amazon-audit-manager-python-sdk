from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .evidence_insights import EvidenceInsights, EvidenceInsightsDict


class ControlInsightsMetadataItem(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the control."""

    id: Optional[str] = UNSET
    """The unique identifier for the control."""

    evidence_insights: Optional[EvidenceInsights] = Field(default=UNSET, alias="evidenceInsights")
    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The time when the control insights were last updated."""


class ControlInsightsMetadataItemDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    evidence_insights: NotRequired[EvidenceInsightsDict]
    last_updated: NotRequired[RFC3339DateTime]
