from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_assessment_framework_control import CreateAssessmentFrameworkControl, CreateAssessmentFrameworkControlDict


class UpdateAssessmentFrameworkControlSet(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the control set."""

    name: str
    """The name of the control set."""

    controls: list[CreateAssessmentFrameworkControl]
    """The list of controls that are contained within the control set."""


class UpdateAssessmentFrameworkControlSetDict(TypedDict):
    id: NotRequired[str]
    name: str
    controls: list[CreateAssessmentFrameworkControlDict]
