from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ControlMetadata(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the control."""

    id: Optional[str] = UNSET
    """The unique identifier for the control."""

    name: Optional[str] = UNSET
    """The name of the control."""

    control_sources: Optional[str] = Field(default=UNSET, alias="controlSources")
    """The data source that determines where Audit Manager collects evidence from for the control."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when the control was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time when the control was most recently updated."""


class ControlMetadataDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    control_sources: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
