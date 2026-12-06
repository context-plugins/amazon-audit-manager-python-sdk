from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchDeleteDelegationByAssessmentError(SdkBaseModel):
    delegation_id: Optional[str] = Field(default=UNSET, alias="delegationId")
    """The identifier for the delegation."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code that the BatchDeleteDelegationByAssessment API returned."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that the BatchDeleteDelegationByAssessment API returned."""


class BatchDeleteDelegationByAssessmentErrorDict(TypedDict):
    delegation_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
