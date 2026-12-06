from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_report_evidence_error import AssessmentReportEvidenceError, AssessmentReportEvidenceErrorDict


class BatchDisassociateAssessmentReportEvidenceResponse(SdkBaseModel):
    evidence_ids: Optional[list[str]] = Field(default=UNSET, alias="evidenceIds")
    """The identifier for the evidence."""

    errors: Optional[list[AssessmentReportEvidenceError]] = UNSET
    """A list of errors that the BatchDisassociateAssessmentReportEvidence API returned."""


class BatchDisassociateAssessmentReportEvidenceResponseDict(TypedDict):
    evidence_ids: NotRequired[list[str]]
    errors: NotRequired[list[AssessmentReportEvidenceErrorDict]]
