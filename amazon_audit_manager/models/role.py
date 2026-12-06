from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role_type import RoleTypeOrStr


class Role(SdkBaseModel):
    role_type: RoleTypeOrStr = Field(alias="roleType")
    """The type of customer persona. In CreateAssessment, roleType can only be PROCESS_OWNER. In UpdateSettings,
    roleType can only be PROCESS_OWNER. In BatchCreateDelegationByAssessment, roleType can only be RESOURCE_OWNER."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role."""


class RoleDict(TypedDict):
    role_type: RoleTypeOrStr
    role_arn: str
