from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .settings import Settings, SettingsDict


class GetSettingsResponse(SdkBaseModel):
    settings: Optional[Settings] = UNSET


class GetSettingsResponseDict(TypedDict):
    settings: NotRequired[SettingsDict]
