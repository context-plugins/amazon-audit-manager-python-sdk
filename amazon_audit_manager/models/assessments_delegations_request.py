from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .create_delegation_request import CreateDelegationRequest, CreateDelegationRequestDict


class AssessmentsDelegationsRequest(SdkBaseModel):
    create_delegation_requests: list[CreateDelegationRequest] = Field(alias="createDelegationRequests")
    """The API request to batch create delegations in Audit Manager."""


class AssessmentsDelegationsRequestDict(TypedDict):
    create_delegation_requests: list[CreateDelegationRequestDict]
