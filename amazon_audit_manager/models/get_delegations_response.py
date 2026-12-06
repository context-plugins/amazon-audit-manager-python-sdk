from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delegation_metadata import DelegationMetadata, DelegationMetadataDict


class GetDelegationsResponse(SdkBaseModel):
    delegations: Optional[list[DelegationMetadata]] = UNSET
    """The list of delegations that the GetDelegations API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class GetDelegationsResponseDict(TypedDict):
    delegations: NotRequired[list[DelegationMetadataDict]]
    next_token: NotRequired[str]
