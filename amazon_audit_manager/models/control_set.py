from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_aws_audit_manager_frameworks_api import (
    ControlAwsAuditManagerFrameworksApi,
    ControlAwsAuditManagerFrameworksApiDict,
)


class ControlSet(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the control set in the assessment. This is the control set name in a plain string format."""

    name: Optional[str] = UNSET
    """The name of the control set."""

    controls: Optional[list[ControlAwsAuditManagerFrameworksApi]] = UNSET
    """The list of controls within the control set."""


class ControlSetDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    controls: NotRequired[list[ControlAwsAuditManagerFrameworksApiDict]]
