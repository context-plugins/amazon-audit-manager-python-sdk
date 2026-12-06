from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .framework import Framework, FrameworkDict


class UpdateAssessmentFrameworkResponse(SdkBaseModel):
    framework: Optional[Framework] = UNSET


class UpdateAssessmentFrameworkResponseDict(TypedDict):
    framework: NotRequired[FrameworkDict]
