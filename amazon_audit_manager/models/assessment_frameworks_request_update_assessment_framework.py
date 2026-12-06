from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_assessment_framework_control_set import (
    UpdateAssessmentFrameworkControlSet,
    UpdateAssessmentFrameworkControlSetDict,
)


class AssessmentFrameworksRequestUpdateAssessmentFramework(SdkBaseModel):
    name: str
    """The name of the framework to be updated."""

    description: Optional[str] = UNSET
    """The description of the updated framework."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The compliance type that the new custom framework supports, such as CIS or HIPAA."""

    control_sets: list[UpdateAssessmentFrameworkControlSet] = Field(alias="controlSets")
    """The control sets that are associated with the framework. The Controls object returns a partial response when
    called through Framework APIs. For a complete Controls object, use GetControl."""


class AssessmentFrameworksRequestUpdateAssessmentFrameworkDict(TypedDict):
    name: str
    description: NotRequired[str]
    compliance_type: NotRequired[str]
    control_sets: list[UpdateAssessmentFrameworkControlSetDict]
