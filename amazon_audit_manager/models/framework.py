from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .control_set import ControlSet, ControlSetDict
from .enums.type_framework import TypeFrameworkOrStr


class Framework(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the framework."""

    id: Optional[str] = UNSET
    """The unique identifier for the framework."""

    name: Optional[str] = UNSET
    """The name of the framework."""

    type_: Optional[TypeFrameworkOrStr] = Field(default=UNSET, alias="type")
    """Specifies whether the framework is a standard framework or a custom framework."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The compliance type that the framework supports, such as CIS or HIPAA."""

    description: Optional[str] = UNSET
    """The description of the framework."""

    logo: Optional[str] = UNSET
    """The logo that's associated with the framework."""

    control_sources: Optional[str] = Field(default=UNSET, alias="controlSources")
    """The control data sources where Audit Manager collects evidence from. This API parameter is no longer
    supported."""

    control_sets: Optional[list[ControlSet]] = Field(default=UNSET, alias="controlSets")
    """The control sets that are associated with the framework. The Controls object returns a partial response when
    called through Framework APIs. For a complete Controls object, use GetControl."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when the framework was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time when the framework was most recently updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user or role that created the framework."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """The user or role that most recently updated the framework."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that are associated with the framework."""


class FrameworkDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeFrameworkOrStr]
    compliance_type: NotRequired[str]
    description: NotRequired[str]
    logo: NotRequired[str]
    control_sources: NotRequired[str]
    control_sets: NotRequired[list[ControlSetDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    last_updated_by: NotRequired[str]
    tags: NotRequired[dict[str, str]]
