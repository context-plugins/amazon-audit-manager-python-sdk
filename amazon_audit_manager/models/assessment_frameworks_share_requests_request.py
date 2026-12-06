from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssessmentFrameworksShareRequestsRequest(SdkBaseModel):
    destination_account: str = Field(alias="destinationAccount")
    """The Amazon Web Services account of the recipient."""

    destination_region: str = Field(alias="destinationRegion")
    """The Amazon Web Services Region of the recipient."""

    comment: Optional[str] = UNSET
    """An optional comment from the sender about the share request."""


class AssessmentFrameworksShareRequestsRequestDict(TypedDict):
    destination_account: str
    destination_region: str
    comment: NotRequired[str]
