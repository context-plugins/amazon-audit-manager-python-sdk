from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceMetadata(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Amazon Web Services service."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the Amazon Web Services service."""

    description: Optional[str] = UNSET
    """The description of the Amazon Web Services service."""

    category: Optional[str] = UNSET
    """The category that the Amazon Web Services service belongs to, such as compute, storage, or database."""


class ServiceMetadataDict(TypedDict):
    name: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    category: NotRequired[str]
