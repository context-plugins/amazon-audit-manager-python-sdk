from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment import Assessment, AssessmentDict
from .role import Role, RoleDict


class GetAssessmentResponse(SdkBaseModel):
    assessment: Optional[Assessment] = UNSET
    user_role: Optional[Role] = Field(default=UNSET, alias="userRole")


class GetAssessmentResponseDict(TypedDict):
    assessment: NotRequired[AssessmentDict]
    user_role: NotRequired[RoleDict]
