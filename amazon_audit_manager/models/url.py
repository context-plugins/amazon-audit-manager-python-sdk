from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Url(SdkBaseModel):
    hyperlink_name: Optional[str] = Field(default=UNSET, alias="hyperlinkName")
    """The name or word that's used as a hyperlink to the URL."""

    link: Optional[str] = UNSET
    """The unique identifier for the internet resource."""


class UrlDict(TypedDict):
    hyperlink_name: NotRequired[str]
    link: NotRequired[str]
