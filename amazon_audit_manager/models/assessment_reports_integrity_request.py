from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssessmentReportsIntegrityRequest(SdkBaseModel):
    s3_relative_path: str = Field(alias="s3RelativePath")
    """The relative path of the Amazon S3 bucket that the assessment report is stored in."""


class AssessmentReportsIntegrityRequestDict(TypedDict):
    s3_relative_path: str
