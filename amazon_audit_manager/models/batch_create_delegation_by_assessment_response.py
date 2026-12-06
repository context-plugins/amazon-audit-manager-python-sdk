from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_delegation_by_assessment_error import (
    BatchCreateDelegationByAssessmentError,
    BatchCreateDelegationByAssessmentErrorDict,
)
from .delegation import Delegation, DelegationDict


class BatchCreateDelegationByAssessmentResponse(SdkBaseModel):
    delegations: Optional[list[Delegation]] = UNSET
    """The delegations that are associated with the assessment."""

    errors: Optional[list[BatchCreateDelegationByAssessmentError]] = UNSET
    """A list of errors that the BatchCreateDelegationByAssessment API returned."""


class BatchCreateDelegationByAssessmentResponseDict(TypedDict):
    delegations: NotRequired[list[DelegationDict]]
    errors: NotRequired[list[BatchCreateDelegationByAssessmentErrorDict]]
