from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .manual_evidence import ManualEvidence, ManualEvidenceDict


class BatchImportEvidenceToAssessmentControlError(SdkBaseModel):
    manual_evidence: Optional[ManualEvidence] = Field(default=UNSET, alias="manualEvidence")
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code that the BatchImportEvidenceToAssessmentControl API returned."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that the BatchImportEvidenceToAssessmentControl API returned."""


class BatchImportEvidenceToAssessmentControlErrorDict(TypedDict):
    manual_evidence: NotRequired[ManualEvidenceDict]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
