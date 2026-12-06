from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_insights_metadata_item import ControlInsightsMetadataItem, ControlInsightsMetadataItemDict


class ListControlInsightsByControlDomainResponse(SdkBaseModel):
    control_insights_metadata: Optional[list[ControlInsightsMetadataItem]] = Field(
        default=UNSET, alias="controlInsightsMetadata"
    )
    """The control analytics data that the ListControlInsightsByControlDomain API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListControlInsightsByControlDomainResponseDict(TypedDict):
    control_insights_metadata: NotRequired[list[ControlInsightsMetadataItemDict]]
    next_token: NotRequired[str]
