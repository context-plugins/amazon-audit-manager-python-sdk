from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .evidence_insights import EvidenceInsights, EvidenceInsightsDict


class ControlInsightsMetadataByAssessmentItem(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the assessment control."""

    id: Optional[str] = UNSET
    """The unique identifier for the assessment control."""

    evidence_insights: Optional[EvidenceInsights] = Field(default=UNSET, alias="evidenceInsights")
    control_set_name: Optional[str] = Field(default=UNSET, alias="controlSetName")
    """The name of the control set that the assessment control belongs to."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The time when the assessment control insights were last updated."""


class ControlInsightsMetadataByAssessmentItemDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    evidence_insights: NotRequired[EvidenceInsightsDict]
    control_set_name: NotRequired[str]
    last_updated: NotRequired[RFC3339DateTime]
