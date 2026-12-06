from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssessmentReportEvidenceError(SdkBaseModel):
    evidence_id: Optional[str] = Field(default=UNSET, alias="evidenceId")
    """The identifier for the evidence."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code that was returned."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that was returned."""


class AssessmentReportEvidenceErrorDict(TypedDict):
    evidence_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
