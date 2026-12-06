from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_type import DestinationTypeOrStr


class AssessmentReportsDestination(SdkBaseModel):
    destination_type: Optional[DestinationTypeOrStr] = Field(default=UNSET, alias="destinationType")
    """The destination type, such as Amazon S3."""

    destination: Optional[str] = UNSET
    """The destination bucket where Audit Manager stores assessment reports."""


class AssessmentReportsDestinationDict(TypedDict):
    destination_type: NotRequired[DestinationTypeOrStr]
    destination: NotRequired[str]
