from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_import_evidence_to_assessment_control_error import (
    BatchImportEvidenceToAssessmentControlError,
    BatchImportEvidenceToAssessmentControlErrorDict,
)


class BatchImportEvidenceToAssessmentControlResponse(SdkBaseModel):
    errors: Optional[list[BatchImportEvidenceToAssessmentControlError]] = UNSET
    """A list of errors that the BatchImportEvidenceToAssessmentControl API returned."""


class BatchImportEvidenceToAssessmentControlResponseDict(TypedDict):
    errors: NotRequired[list[BatchImportEvidenceToAssessmentControlErrorDict]]
