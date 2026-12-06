from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_framework_share_request import AssessmentFrameworkShareRequest, AssessmentFrameworkShareRequestDict


class UpdateAssessmentFrameworkShareResponse(SdkBaseModel):
    assessment_framework_share_request: Optional[AssessmentFrameworkShareRequest] = Field(
        default=UNSET, alias="assessmentFrameworkShareRequest"
    )


class UpdateAssessmentFrameworkShareResponseDict(TypedDict):
    assessment_framework_share_request: NotRequired[AssessmentFrameworkShareRequestDict]
