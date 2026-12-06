from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment(SdkBaseModel):
    delegation_ids: list[str] = Field(alias="delegationIds")
    """The identifiers for the delegations."""


class AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict(TypedDict):
    delegation_ids: list[str]
