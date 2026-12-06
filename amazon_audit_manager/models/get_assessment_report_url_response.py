from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .url import Url, UrlDict


class GetAssessmentReportUrlResponse(SdkBaseModel):
    pre_signed_url: Optional[Url] = Field(default=UNSET, alias="preSignedUrl")


class GetAssessmentReportUrlResponseDict(TypedDict):
    pre_signed_url: NotRequired[UrlDict]
