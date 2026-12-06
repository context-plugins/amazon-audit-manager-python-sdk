from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetEvidenceFileUploadUrlResponse(SdkBaseModel):
    evidence_file_name: Optional[str] = Field(default=UNSET, alias="evidenceFileName")
    """The name of the uploaded manual evidence file that the presigned URL was generated for."""

    upload_url: Optional[str] = Field(default=UNSET, alias="uploadUrl")
    """The presigned URL that was generated."""


class GetEvidenceFileUploadUrlResponseDict(TypedDict):
    evidence_file_name: NotRequired[str]
    upload_url: NotRequired[str]
