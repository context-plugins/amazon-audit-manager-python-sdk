from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssessmentsDisassociateFromAssessmentReportRequest(SdkBaseModel):
    evidence_folder_id: str = Field(alias="evidenceFolderId")
    """The unique identifier for the folder that the evidence is stored in."""


class AssessmentsDisassociateFromAssessmentReportRequestDict(TypedDict):
    evidence_folder_id: str
