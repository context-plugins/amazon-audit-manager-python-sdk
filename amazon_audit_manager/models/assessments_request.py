from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_reports_destination import AssessmentReportsDestination, AssessmentReportsDestinationDict
from .role import Role, RoleDict
from .scope import Scope, ScopeDict


class AssessmentsRequest(SdkBaseModel):
    name: str
    """The name of the assessment to be created."""

    description: Optional[str] = UNSET
    """The optional description of the assessment to be created."""

    assessment_reports_destination: AssessmentReportsDestination = Field(alias="assessmentReportsDestination")
    scope: Scope
    roles: list[Role]
    """The list of roles for the assessment."""

    framework_id: str = Field(alias="frameworkId")
    """The identifier for the framework that the assessment will be created from."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that are associated with the assessment."""


class AssessmentsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    assessment_reports_destination: AssessmentReportsDestinationDict
    scope: ScopeDict
    roles: list[RoleDict]
    framework_id: str
    tags: NotRequired[dict[str, str]]
