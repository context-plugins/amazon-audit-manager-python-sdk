from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManualEvidence(SdkBaseModel):
    s3_resource_path: Optional[str] = Field(default=UNSET, alias="s3ResourcePath")
    """The S3 URL of the object that's imported as manual evidence."""

    text_response: Optional[str] = Field(default=UNSET, alias="textResponse")
    """The plain text response that's entered and saved as manual evidence."""

    evidence_file_name: Optional[str] = Field(default=UNSET, alias="evidenceFileName")
    """The name of the file that's uploaded as manual evidence. This name is populated using the evidenceFileName value
    from the GetEvidenceFileUploadUrl API response."""


class ManualEvidenceDict(TypedDict):
    s3_resource_path: NotRequired[str]
    text_response: NotRequired[str]
    evidence_file_name: NotRequired[str]
