from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAssessmentFrameworkControl(SdkBaseModel):
    id: str
    """The unique identifier of the control."""


class CreateAssessmentFrameworkControlDict(TypedDict):
    id: str
