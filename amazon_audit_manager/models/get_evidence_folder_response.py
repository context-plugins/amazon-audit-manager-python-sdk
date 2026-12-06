from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_evidence_folder import AssessmentEvidenceFolder, AssessmentEvidenceFolderDict


class GetEvidenceFolderResponse(SdkBaseModel):
    evidence_folder: Optional[AssessmentEvidenceFolder] = Field(default=UNSET, alias="evidenceFolder")


class GetEvidenceFolderResponseDict(TypedDict):
    evidence_folder: NotRequired[AssessmentEvidenceFolderDict]
