from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evidence import Evidence, EvidenceDict


class GetEvidenceResponse(SdkBaseModel):
    evidence: Optional[Evidence] = UNSET


class GetEvidenceResponseDict(TypedDict):
    evidence: NotRequired[EvidenceDict]
