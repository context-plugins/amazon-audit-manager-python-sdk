from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FrameworkMetadata(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the framework."""

    description: Optional[str] = UNSET
    """The description of the framework."""

    logo: Optional[str] = UNSET
    """The logo that's associated with the framework."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The compliance standard that's associated with the framework. For example, this could be PCI DSS or HIPAA."""


class FrameworkMetadataDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    logo: NotRequired[str]
    compliance_type: NotRequired[str]
