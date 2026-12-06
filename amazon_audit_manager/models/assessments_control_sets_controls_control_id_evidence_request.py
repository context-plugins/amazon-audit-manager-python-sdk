from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .manual_evidence import ManualEvidence, ManualEvidenceDict


class AssessmentsControlSetsControlsControlIdEvidenceRequest(SdkBaseModel):
    manual_evidence: list[ManualEvidence] = Field(alias="manualEvidence")
    """The list of manual evidence objects."""


class AssessmentsControlSetsControlsControlIdEvidenceRequestDict(TypedDict):
    manual_evidence: list[ManualEvidenceDict]
