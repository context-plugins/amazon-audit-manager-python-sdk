from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_control_set import AssessmentControlSet, AssessmentControlSetDict
from .framework_metadata import FrameworkMetadata, FrameworkMetadataDict


class AssessmentFramework(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the framework."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the framework."""

    metadata: Optional[FrameworkMetadata] = UNSET
    control_sets: Optional[list[AssessmentControlSet]] = Field(default=UNSET, alias="controlSets")
    """The control sets that are associated with the framework."""


class AssessmentFrameworkDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    metadata: NotRequired[FrameworkMetadataDict]
    control_sets: NotRequired[list[AssessmentControlSetDict]]
