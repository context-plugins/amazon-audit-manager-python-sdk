from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_reports_destination import AssessmentReportsDestination, AssessmentReportsDestinationDict
from .role import Role, RoleDict
from .scope import Scope, ScopeDict


class AssessmentsRequestUpdateAssessment(SdkBaseModel):
    assessment_name: Optional[str] = Field(default=UNSET, alias="assessmentName")
    """The name of the assessment to be updated."""

    assessment_description: Optional[str] = Field(default=UNSET, alias="assessmentDescription")
    """The description of the assessment."""

    scope: Scope
    assessment_reports_destination: Optional[AssessmentReportsDestination] = Field(
        default=UNSET, alias="assessmentReportsDestination"
    )
    roles: Optional[list[Role]] = UNSET
    """The list of roles for the assessment."""


class AssessmentsRequestUpdateAssessmentDict(TypedDict):
    assessment_name: NotRequired[str]
    assessment_description: NotRequired[str]
    scope: ScopeDict
    assessment_reports_destination: NotRequired[AssessmentReportsDestinationDict]
    roles: NotRequired[list[RoleDict]]
