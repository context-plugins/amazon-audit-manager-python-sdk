from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_delete_delegation_by_assessment_error import (
    BatchDeleteDelegationByAssessmentError,
    BatchDeleteDelegationByAssessmentErrorDict,
)


class BatchDeleteDelegationByAssessmentResponse(SdkBaseModel):
    errors: Optional[list[BatchDeleteDelegationByAssessmentError]] = UNSET
    """A list of errors that the BatchDeleteDelegationByAssessment API returned."""


class BatchDeleteDelegationByAssessmentResponseDict(TypedDict):
    errors: NotRequired[list[BatchDeleteDelegationByAssessmentErrorDict]]
