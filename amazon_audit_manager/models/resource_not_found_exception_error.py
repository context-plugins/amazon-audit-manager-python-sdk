from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The unique identifier for the resource."""

    resource_type: str = Field(alias="resourceType")
    """The type of resource that's affected by the error."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
