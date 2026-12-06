from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .settings import Settings, SettingsDict


class UpdateSettingsResponse(SdkBaseModel):
    settings: Optional[Settings] = UNSET


class UpdateSettingsResponseDict(TypedDict):
    settings: NotRequired[SettingsDict]
