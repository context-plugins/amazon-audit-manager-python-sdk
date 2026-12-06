from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_framework_share_request_aws_audit_manager_operations_api import (
    AssessmentFrameworkShareRequestAwsAuditManagerOperationsApi,
    AssessmentFrameworkShareRequestAwsAuditManagerOperationsApiDict,
)


class StartAssessmentFrameworkShareResponse(SdkBaseModel):
    assessment_framework_share_request: Optional[AssessmentFrameworkShareRequestAwsAuditManagerOperationsApi] = Field(
        default=UNSET, alias="assessmentFrameworkShareRequest"
    )


class StartAssessmentFrameworkShareResponseDict(TypedDict):
    assessment_framework_share_request: NotRequired[AssessmentFrameworkShareRequestAwsAuditManagerOperationsApiDict]
