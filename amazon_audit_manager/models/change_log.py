from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_aws_audit_manager_operations_api import ActionAwsAuditManagerOperationsApiOrStr
from .enums.object_type import ObjectTypeOrStr


class ChangeLog(SdkBaseModel):
    object_type: Optional[ObjectTypeOrStr] = Field(default=UNSET, alias="objectType")
    """The object that was changed, such as an assessment, control, or control set."""

    object_name: Optional[str] = Field(default=UNSET, alias="objectName")
    """The name of the object that changed. This could be the name of an assessment, control, or control set."""

    action: Optional[ActionAwsAuditManagerOperationsApiOrStr] = UNSET
    """The action that was performed."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when the action was performed and the changelog record was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user or role that performed the action."""


class ChangeLogDict(TypedDict):
    object_type: NotRequired[ObjectTypeOrStr]
    object_name: NotRequired[str]
    action: NotRequired[ActionAwsAuditManagerOperationsApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
