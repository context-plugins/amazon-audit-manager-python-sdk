from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.action import ActionOrStr
from .enums.request_type_assessment_framework_share_requests_request import (
    RequestTypeAssessmentFrameworkShareRequestsRequestOrStr,
)


class AssessmentFrameworkShareRequestsRequest(SdkBaseModel):
    request_type: RequestTypeAssessmentFrameworkShareRequestsRequestOrStr = Field(alias="requestType")
    """Specifies whether the share request is a sent request or a received request."""

    action: ActionOrStr
    """Specifies the update action for the share request."""


class AssessmentFrameworkShareRequestsRequestDict(TypedDict):
    request_type: RequestTypeAssessmentFrameworkShareRequestsRequestOrStr
    action: ActionOrStr
