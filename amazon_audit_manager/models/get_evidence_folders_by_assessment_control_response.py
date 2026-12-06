from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_evidence_folder import AssessmentEvidenceFolder, AssessmentEvidenceFolderDict


class GetEvidenceFoldersByAssessmentControlResponse(SdkBaseModel):
    evidence_folders: Optional[list[AssessmentEvidenceFolder]] = Field(default=UNSET, alias="evidenceFolders")
    """The list of evidence folders that the GetEvidenceFoldersByAssessmentControl API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class GetEvidenceFoldersByAssessmentControlResponseDict(TypedDict):
    evidence_folders: NotRequired[list[AssessmentEvidenceFolderDict]]
    next_token: NotRequired[str]
