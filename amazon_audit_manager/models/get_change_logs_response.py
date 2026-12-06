from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_log import ChangeLog, ChangeLogDict


class GetChangeLogsResponse(SdkBaseModel):
    change_logs: Optional[list[ChangeLog]] = Field(default=UNSET, alias="changeLogs")
    """The list of user activity for the control."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class GetChangeLogsResponseDict(TypedDict):
    change_logs: NotRequired[list[ChangeLogDict]]
    next_token: NotRequired[str]
