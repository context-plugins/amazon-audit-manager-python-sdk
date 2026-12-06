from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_metadata import ControlMetadata, ControlMetadataDict


class ListControlsResponse(SdkBaseModel):
    control_metadata_list: Optional[list[ControlMetadata]] = Field(default=UNSET, alias="controlMetadataList")
    """A list of metadata that the ListControls API returns for each control."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListControlsResponseDict(TypedDict):
    control_metadata_list: NotRequired[list[ControlMetadataDict]]
    next_token: NotRequired[str]
