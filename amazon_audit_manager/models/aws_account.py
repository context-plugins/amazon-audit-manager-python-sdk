from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsAccount(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier for the Amazon Web Services account."""

    email_address: Optional[str] = Field(default=UNSET, alias="emailAddress")
    """The email address that's associated with the Amazon Web Services account."""

    name: Optional[str] = UNSET
    """The name of the Amazon Web Services account."""


class AwsAccountDict(TypedDict):
    id: NotRequired[str]
    email_address: NotRequired[str]
    name: NotRequired[str]
