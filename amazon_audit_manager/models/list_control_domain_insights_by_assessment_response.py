from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_domain_insights import ControlDomainInsights, ControlDomainInsightsDict


class ListControlDomainInsightsByAssessmentResponse(SdkBaseModel):
    control_domain_insights: Optional[list[ControlDomainInsights]] = Field(default=UNSET, alias="controlDomainInsights")
    """The control domain analytics data that the ListControlDomainInsightsByAssessment API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListControlDomainInsightsByAssessmentResponseDict(TypedDict):
    control_domain_insights: NotRequired[list[ControlDomainInsightsDict]]
    next_token: NotRequired[str]
