from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment import Assessment, AssessmentDict


class UpdateAssessmentStatusResponse(SdkBaseModel):
    assessment: Optional[Assessment] = UNSET


class UpdateAssessmentStatusResponseDict(TypedDict):
    assessment: NotRequired[AssessmentDict]
