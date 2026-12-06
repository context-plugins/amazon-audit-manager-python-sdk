from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: Optional[ReasonOrStr] = UNSET
    """The reason the request failed validation."""

    fields: Optional[list[ValidationExceptionField]] = UNSET
    """The fields that caused the error, if applicable."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonOrStr]
    fields: NotRequired[list[ValidationExceptionFieldDict]]
