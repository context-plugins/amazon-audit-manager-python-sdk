from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_control import AssessmentControl, AssessmentControlDict


class UpdateAssessmentControlResponse(SdkBaseModel):
    control: Optional[AssessmentControl] = UNSET


class UpdateAssessmentControlResponseDict(TypedDict):
    control: NotRequired[AssessmentControlDict]
