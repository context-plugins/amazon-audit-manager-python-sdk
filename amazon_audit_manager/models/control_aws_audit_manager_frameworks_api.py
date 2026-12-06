from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .control_mapping_source import ControlMappingSource, ControlMappingSourceDict
from .enums.state import StateOrStr
from .enums.type_control import TypeControlOrStr


class ControlAwsAuditManagerFrameworksApi(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the control."""

    id: Optional[str] = UNSET
    """The unique identifier for the control."""

    type_: Optional[TypeControlOrStr] = Field(default=UNSET, alias="type")
    """Specifies whether the control is a standard control or a custom control."""

    name: Optional[str] = UNSET
    """The name of the control."""

    description: Optional[str] = UNSET
    """The description of the control."""

    testing_information: Optional[str] = Field(default=UNSET, alias="testingInformation")
    """The steps that you should follow to determine if the control has been satisfied."""

    action_plan_title: Optional[str] = Field(default=UNSET, alias="actionPlanTitle")
    """The title of the action plan for remediating the control."""

    action_plan_instructions: Optional[str] = Field(default=UNSET, alias="actionPlanInstructions")
    """The recommended actions to carry out if the control isn't fulfilled."""

    control_sources: Optional[str] = Field(default=UNSET, alias="controlSources")
    """The data source types that determine where Audit Manager collects evidence from for the control."""

    control_mapping_sources: Optional[list[ControlMappingSource]] = Field(default=UNSET, alias="controlMappingSources")
    """The data mapping sources for the control."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when the control was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time when the control was most recently updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user or role that created the control."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """The user or role that most recently updated the control."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the control."""

    state: Optional[StateOrStr] = UNSET
    """The state of the control. The END_OF_SUPPORT state is applicable to standard controls only. This state indicates
    that the standard control can still be used to collect evidence, but Audit Manager is no longer updating or
    maintaining that control."""


class ControlAwsAuditManagerFrameworksApiDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    type_: NotRequired[TypeControlOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    testing_information: NotRequired[str]
    action_plan_title: NotRequired[str]
    action_plan_instructions: NotRequired[str]
    control_sources: NotRequired[str]
    control_mapping_sources: NotRequired[list[ControlMappingSourceDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    last_updated_by: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    state: NotRequired[StateOrStr]
