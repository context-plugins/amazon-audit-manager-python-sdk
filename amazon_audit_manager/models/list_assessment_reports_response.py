from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_report_metadata import AssessmentReportMetadata, AssessmentReportMetadataDict


class ListAssessmentReportsResponse(SdkBaseModel):
    assessment_reports: Optional[list[AssessmentReportMetadata]] = Field(default=UNSET, alias="assessmentReports")
    """The list of assessment reports that the ListAssessmentReports API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListAssessmentReportsResponseDict(TypedDict):
    assessment_reports: NotRequired[list[AssessmentReportMetadataDict]]
    next_token: NotRequired[str]
