from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_control_set import AssessmentControlSet, AssessmentControlSetDict


class UpdateAssessmentControlSetStatusResponse(SdkBaseModel):
    control_set: Optional[AssessmentControlSet] = Field(default=UNSET, alias="controlSet")


class UpdateAssessmentControlSetStatusResponseDict(TypedDict):
    control_set: NotRequired[AssessmentControlSetDict]
