from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_control import AssessmentControl, AssessmentControlDict
from .delegation import Delegation, DelegationDict
from .enums.status_assessment_control_set import StatusAssessmentControlSetOrStr
from .role import Role, RoleDict


class AssessmentControlSet(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the control set in the assessment. This is the control set name in a plain string format."""

    description: Optional[str] = UNSET
    """The description for the control set."""

    status: Optional[StatusAssessmentControlSetOrStr] = UNSET
    """The current status of the control set."""

    roles: Optional[list[Role]] = UNSET
    """The roles that are associated with the control set."""

    controls: Optional[list[AssessmentControl]] = UNSET
    """The list of controls that's contained with the control set."""

    delegations: Optional[list[Delegation]] = UNSET
    """The delegations that are associated with the control set."""

    system_evidence_count: Optional[int] = Field(default=UNSET, alias="systemEvidenceCount")
    """The total number of evidence objects that are retrieved automatically for the control set."""

    manual_evidence_count: Optional[int] = Field(default=UNSET, alias="manualEvidenceCount")
    """The total number of evidence objects that are uploaded manually to the control set."""


class AssessmentControlSetDict(TypedDict):
    id: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAssessmentControlSetOrStr]
    roles: NotRequired[list[RoleDict]]
    controls: NotRequired[list[AssessmentControlDict]]
    delegations: NotRequired[list[DelegationDict]]
    system_evidence_count: NotRequired[int]
    manual_evidence_count: NotRequired[int]
