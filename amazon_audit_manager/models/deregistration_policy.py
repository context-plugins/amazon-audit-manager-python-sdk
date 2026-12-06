from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delete_resources import DeleteResourcesOrStr


class DeregistrationPolicy(SdkBaseModel):
    delete_resources: Optional[DeleteResourcesOrStr] = Field(default=UNSET, alias="deleteResources")
    """Specifies which Audit Manager data will be deleted when you deregister Audit Manager. If you set the value to
    ALL, all of your data is deleted within seven days of deregistration. If you set the value to DEFAULT, none of your
    data is deleted at the time of deregistration. However, keep in mind that the Audit Manager data retention policy
    still applies. As a result, any evidence data will be deleted two years after its creation date. Your other Audit
    Manager resources will continue to exist indefinitely."""


class DeregistrationPolicyDict(TypedDict):
    delete_resources: NotRequired[DeleteResourcesOrStr]
