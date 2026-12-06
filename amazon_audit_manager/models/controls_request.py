from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_control_mapping_source import CreateControlMappingSource, CreateControlMappingSourceDict


class ControlsRequest(SdkBaseModel):
    name: str
    """The name of the control."""

    description: Optional[str] = UNSET
    """The description of the control."""

    testing_information: Optional[str] = Field(default=UNSET, alias="testingInformation")
    """The steps to follow to determine if the control is satisfied."""

    action_plan_title: Optional[str] = Field(default=UNSET, alias="actionPlanTitle")
    """The title of the action plan for remediating the control."""

    action_plan_instructions: Optional[str] = Field(default=UNSET, alias="actionPlanInstructions")
    """The recommended actions to carry out if the control isn't fulfilled."""

    control_mapping_sources: list[CreateControlMappingSource] = Field(alias="controlMappingSources")
    """The data mapping sources for the control."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that are associated with the control."""


class ControlsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    testing_information: NotRequired[str]
    action_plan_title: NotRequired[str]
    action_plan_instructions: NotRequired[str]
    control_mapping_sources: list[CreateControlMappingSourceDict]
    tags: NotRequired[dict[str, str]]
