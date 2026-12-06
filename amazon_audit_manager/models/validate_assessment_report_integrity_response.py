from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidateAssessmentReportIntegrityResponse(SdkBaseModel):
    signature_valid: Optional[bool] = Field(default=UNSET, alias="signatureValid")
    """Specifies whether the signature key is valid."""

    signature_algorithm: Optional[str] = Field(default=UNSET, alias="signatureAlgorithm")
    """The signature algorithm that's used to code sign the assessment report file."""

    signature_date_time: Optional[str] = Field(default=UNSET, alias="signatureDateTime")
    """The date and time signature that specifies when the assessment report was created."""

    signature_key_id: Optional[str] = Field(default=UNSET, alias="signatureKeyId")
    """The unique identifier for the validation signature key."""

    validation_errors: Optional[list[str]] = Field(default=UNSET, alias="validationErrors")
    """Represents any errors that occurred when validating the assessment report."""


class ValidateAssessmentReportIntegrityResponseDict(TypedDict):
    signature_valid: NotRequired[bool]
    signature_algorithm: NotRequired[str]
    signature_date_time: NotRequired[str]
    signature_key_id: NotRequired[str]
    validation_errors: NotRequired[list[str]]
