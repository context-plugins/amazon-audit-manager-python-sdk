from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_framework_share_request import AssessmentFrameworkShareRequest, AssessmentFrameworkShareRequestDict


class ListAssessmentFrameworkShareRequestsResponse(SdkBaseModel):
    assessment_framework_share_requests: Optional[list[AssessmentFrameworkShareRequest]] = Field(
        default=UNSET, alias="assessmentFrameworkShareRequests"
    )
    """The list of share requests that the ListAssessmentFrameworkShareRequests API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListAssessmentFrameworkShareRequestsResponseDict(TypedDict):
    assessment_framework_share_requests: NotRequired[list[AssessmentFrameworkShareRequestDict]]
    next_token: NotRequired[str]
