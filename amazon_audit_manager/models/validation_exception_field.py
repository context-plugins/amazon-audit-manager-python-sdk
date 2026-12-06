from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the validation error."""

    message: str
    """The body of the error message."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
