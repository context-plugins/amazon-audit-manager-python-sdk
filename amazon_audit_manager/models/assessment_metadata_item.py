from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .delegation import Delegation, DelegationDict
from .enums.status_variant_fmevrk import StatusVariantFmevrkOrStr
from .role import Role, RoleDict


class AssessmentMetadataItem(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the assessment."""

    id: Optional[str] = UNSET
    """The unique identifier for the assessment."""

    compliance_type: Optional[str] = Field(default=UNSET, alias="complianceType")
    """The name of the compliance standard that's related to the assessment, such as PCI-DSS."""

    status: Optional[StatusVariantFmevrkOrStr] = UNSET
    """The current status of the assessment."""

    roles: Optional[list[Role]] = UNSET
    """The roles that are associated with the assessment."""

    delegations: Optional[list[Delegation]] = UNSET
    """The delegations that are associated with the assessment."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Specifies when the assessment was created."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The time of the most recent update."""


class AssessmentMetadataItemDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    compliance_type: NotRequired[str]
    status: NotRequired[StatusVariantFmevrkOrStr]
    roles: NotRequired[list[RoleDict]]
    delegations: NotRequired[list[DelegationDict]]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated: NotRequired[RFC3339DateTime]
