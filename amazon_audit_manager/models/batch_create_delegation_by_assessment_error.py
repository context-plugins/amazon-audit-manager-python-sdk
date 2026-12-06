from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_delegation_request import CreateDelegationRequest, CreateDelegationRequestDict


class BatchCreateDelegationByAssessmentError(SdkBaseModel):
    create_delegation_request: Optional[CreateDelegationRequest] = Field(default=UNSET, alias="createDelegationRequest")
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code that the BatchCreateDelegationByAssessment API returned."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that the BatchCreateDelegationByAssessment API returned."""


class BatchCreateDelegationByAssessmentErrorDict(TypedDict):
    create_delegation_request: NotRequired[CreateDelegationRequestDict]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
