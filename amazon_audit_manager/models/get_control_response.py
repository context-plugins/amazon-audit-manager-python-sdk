from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control import Control, ControlDict


class GetControlResponse(SdkBaseModel):
    control: Optional[Control] = UNSET


class GetControlResponseDict(TypedDict):
    control: NotRequired[ControlDict]
