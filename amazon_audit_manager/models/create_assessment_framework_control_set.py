from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_assessment_framework_control import CreateAssessmentFrameworkControl, CreateAssessmentFrameworkControlDict


class CreateAssessmentFrameworkControlSet(SdkBaseModel):
    name: str
    """The name of the control set."""

    controls: Optional[list[CreateAssessmentFrameworkControl]] = UNSET
    """The list of controls within the control set. This doesn't contain the control set ID."""


class CreateAssessmentFrameworkControlSetDict(TypedDict):
    name: str
    controls: NotRequired[list[CreateAssessmentFrameworkControlDict]]
