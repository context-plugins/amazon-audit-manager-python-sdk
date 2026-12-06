from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.control_status import ControlStatusOrStr


class AssessmentsControlSetsControlsControlIdRequest(SdkBaseModel):
    control_status: Optional[ControlStatusOrStr] = Field(default=UNSET, alias="controlStatus")
    """The status of the control."""

    comment_body: Optional[str] = Field(default=UNSET, alias="commentBody")
    """The comment body text for the control."""


class AssessmentsControlSetsControlsControlIdRequestDict(TypedDict):
    control_status: NotRequired[ControlStatusOrStr]
    comment_body: NotRequired[str]
