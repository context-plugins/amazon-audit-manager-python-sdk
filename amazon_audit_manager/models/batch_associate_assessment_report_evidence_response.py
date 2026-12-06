from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_report_evidence_error import AssessmentReportEvidenceError, AssessmentReportEvidenceErrorDict


class BatchAssociateAssessmentReportEvidenceResponse(SdkBaseModel):
    evidence_ids: Optional[list[str]] = Field(default=UNSET, alias="evidenceIds")
    """The list of evidence identifiers."""

    errors: Optional[list[AssessmentReportEvidenceError]] = UNSET
    """A list of errors that the BatchAssociateAssessmentReportEvidence API returned."""


class BatchAssociateAssessmentReportEvidenceResponseDict(TypedDict):
    evidence_ids: NotRequired[list[str]]
    errors: NotRequired[list[AssessmentReportEvidenceErrorDict]]
