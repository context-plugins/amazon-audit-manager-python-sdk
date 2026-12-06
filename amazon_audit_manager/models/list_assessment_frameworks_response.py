from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_framework_metadata import AssessmentFrameworkMetadata, AssessmentFrameworkMetadataDict


class ListAssessmentFrameworksResponse(SdkBaseModel):
    framework_metadata_list: Optional[list[AssessmentFrameworkMetadata]] = Field(
        default=UNSET, alias="frameworkMetadataList"
    )
    """A list of metadata that the ListAssessmentFrameworks API returns for each framework."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListAssessmentFrameworksResponseDict(TypedDict):
    framework_metadata_list: NotRequired[list[AssessmentFrameworkMetadataDict]]
    next_token: NotRequired[str]
