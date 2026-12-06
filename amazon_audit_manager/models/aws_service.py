from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsService(SdkBaseModel):
    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the Amazon Web Services service."""


class AwsServiceDict(TypedDict):
    service_name: NotRequired[str]
