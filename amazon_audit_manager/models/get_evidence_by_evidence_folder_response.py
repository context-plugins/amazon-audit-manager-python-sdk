from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evidence import Evidence, EvidenceDict


class GetEvidenceByEvidenceFolderResponse(SdkBaseModel):
    evidence: Optional[list[Evidence]] = UNSET
    """The list of evidence that the GetEvidenceByEvidenceFolder API returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that's used to fetch the next set of results."""


class GetEvidenceByEvidenceFolderResponseDict(TypedDict):
    evidence: NotRequired[list[EvidenceDict]]
    next_token: NotRequired[str]
