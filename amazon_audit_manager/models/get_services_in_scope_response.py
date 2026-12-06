from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_metadata import ServiceMetadata, ServiceMetadataDict


class GetServicesInScopeResponse(SdkBaseModel):
    service_metadata: Optional[list[ServiceMetadata]] = Field(default=UNSET, alias="serviceMetadata")
    """The metadata that's associated with the Amazon Web Services service."""


class GetServicesInScopeResponseDict(TypedDict):
    service_metadata: NotRequired[list[ServiceMetadataDict]]
