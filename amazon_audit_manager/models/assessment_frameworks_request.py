from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_assessment_framework_control_set import (
    CreateAssessmentFrameworkControlSet,
    CreateAssessmentFrameworkControlSetDict,
)


class AssessmentFrameworksRequest(SdkBaseModel):
    name: str
    """The name of the new custom framework."""

    description: Optional[str] = UNSET
    """An optional description for the new custom framework."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The compliance type that the new custom framework supports, such as CIS or HIPAA."""

    control_sets: list[CreateAssessmentFrameworkControlSet] = Field(alias="controlSets")
    """The control sets that are associated with the framework. The Controls object returns a partial response when
    called through Framework APIs. For a complete Controls object, use GetControl."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that are associated with the framework."""


class AssessmentFrameworksRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    compliance_type: NotRequired[str]
    control_sets: list[CreateAssessmentFrameworkControlSetDict]
    tags: NotRequired[dict[str, str]]
