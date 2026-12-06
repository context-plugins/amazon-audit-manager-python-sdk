from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification import Notification, NotificationDict


class ListNotificationsResponse(SdkBaseModel):
    notifications: Optional[list[Notification]] = UNSET
    """The returned list of notifications."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListNotificationsResponseDict(TypedDict):
    notifications: NotRequired[list[NotificationDict]]
    next_token: NotRequired[str]
