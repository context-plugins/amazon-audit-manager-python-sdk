from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListKeywordsForDataSourceResponse(SdkBaseModel):
    keywords: Optional[list[str]] = UNSET
    """The list of keywords for the control mapping source."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class ListKeywordsForDataSourceResponseDict(TypedDict):
    keywords: NotRequired[list[str]]
    next_token: NotRequired[str]
