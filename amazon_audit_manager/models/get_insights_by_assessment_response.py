from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insights_by_assessment import InsightsByAssessment, InsightsByAssessmentDict


class GetInsightsByAssessmentResponse(SdkBaseModel):
    insights: Optional[InsightsByAssessment] = UNSET


class GetInsightsByAssessmentResponseDict(TypedDict):
    insights: NotRequired[InsightsByAssessmentDict]
