from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssessmentsAssociateToAssessmentReportRequest(SdkBaseModel):
    evidence_folder_id: str = Field(alias="evidenceFolderId")
    """The identifier for the folder that the evidence is stored in."""


class AssessmentsAssociateToAssessmentReportRequestDict(TypedDict):
    evidence_folder_id: str
