from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Notification(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the notification."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="assessmentId")
    """The identifier for the assessment."""

    assessment_name: Optional[str] = Field(default=UNSET, alias="assessmentName")
    """The name of the related assessment."""

    control_set_id: Optional[str] = Field(default=UNSET, alias="controlSetId")
    """The identifier for the control set."""

    control_set_name: Optional[str] = Field(default=UNSET, alias="controlSetName")
    """Specifies the name of the control set that the notification is about."""

    description: Optional[str] = UNSET
    """The description of the notification."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="eventTime")
    """The time when the notification was sent."""

    source: Optional[str] = UNSET
    """The sender of the notification."""


class NotificationDict(TypedDict):
    id: NotRequired[str]
    assessment_id: NotRequired[str]
    assessment_name: NotRequired[str]
    control_set_id: NotRequired[str]
    control_set_name: NotRequired[str]
    description: NotRequired[str]
    event_time: NotRequired[RFC3339DateTime]
    source: NotRequired[str]
