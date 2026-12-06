from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Resource(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) for the resource."""

    value: Optional[str] = UNSET
    """The value of the resource."""

    compliance_check: Optional[str] = Field(default=UNSET, alias="complianceCheck")
    """The evaluation status for a resource that was assessed when collecting compliance check evidence. Audit Manager
    classes the resource as non-compliant if Security Hub CSPM reports a Fail result, or if Config reports a
    Non-compliant result. Audit Manager classes the resource as compliant if Security Hub CSPM reports a Pass result, or
    if Config reports a Compliant result. If a compliance check isn't available or applicable, then no compliance
    evaluation can be made for that resource. This is the case if a resource assessment uses Config or Security Hub CSPM
    as the underlying data source type, but"""


class ResourceDict(TypedDict):
    arn: NotRequired[str]
    value: NotRequired[str]
    compliance_check: NotRequired[str]
