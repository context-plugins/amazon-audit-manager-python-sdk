from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_report import AssessmentReport, AssessmentReportDict


class CreateAssessmentReportResponse(SdkBaseModel):
    assessment_report: Optional[AssessmentReport] = Field(default=UNSET, alias="assessmentReport")


class CreateAssessmentReportResponseDict(TypedDict):
    assessment_report: NotRequired[AssessmentReportDict]
