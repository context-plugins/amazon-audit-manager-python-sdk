from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control import Control, ControlDict


class CreateControlResponse(SdkBaseModel):
    control: Optional[Control] = UNSET


class CreateControlResponseDict(TypedDict):
    control: NotRequired[ControlDict]
