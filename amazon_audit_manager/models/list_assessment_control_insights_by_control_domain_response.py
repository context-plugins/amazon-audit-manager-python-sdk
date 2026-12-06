from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_insights_metadata_by_assessment_item import (
    ControlInsightsMetadataByAssessmentItem,
    ControlInsightsMetadataByAssessmentItemDict,
)


class ListAssessmentControlInsightsByControlDomainResponse(SdkBaseModel):
    control_insights_by_assessment: Optional[list[ControlInsightsMetadataByAssessmentItem]] = Field(
        default=UNSET, alias="controlInsightsByAssessment"
    )
    """The assessment control analytics data that the ListAssessmentControlInsightsByControlDomain API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListAssessmentControlInsightsByControlDomainResponseDict(TypedDict):
    control_insights_by_assessment: NotRequired[list[ControlInsightsMetadataByAssessmentItemDict]]
    next_token: NotRequired[str]
