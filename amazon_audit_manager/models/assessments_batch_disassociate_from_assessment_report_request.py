from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssessmentsBatchDisassociateFromAssessmentReportRequest(SdkBaseModel):
    evidence_folder_id: str = Field(alias="evidenceFolderId")
    """The identifier for the folder that the evidence is stored in."""

    evidence_ids: list[str] = Field(alias="evidenceIds")
    """The list of evidence identifiers."""


class AssessmentsBatchDisassociateFromAssessmentReportRequestDict(TypedDict):
    evidence_folder_id: str
    evidence_ids: list[str]
