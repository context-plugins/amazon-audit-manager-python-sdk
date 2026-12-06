from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_metadata_item import AssessmentMetadataItem, AssessmentMetadataItemDict


class ListAssessmentsResponse(SdkBaseModel):
    assessment_metadata: Optional[list[AssessmentMetadataItem]] = Field(default=UNSET, alias="assessmentMetadata")
    """The metadata that the ListAssessments API returns for each assessment."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListAssessmentsResponseDict(TypedDict):
    assessment_metadata: NotRequired[list[AssessmentMetadataItemDict]]
    next_token: NotRequired[str]
