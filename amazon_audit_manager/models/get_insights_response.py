from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insights import Insights, InsightsDict


class GetInsightsResponse(SdkBaseModel):
    insights: Optional[Insights] = UNSET


class GetInsightsResponseDict(TypedDict):
    insights: NotRequired[InsightsDict]
