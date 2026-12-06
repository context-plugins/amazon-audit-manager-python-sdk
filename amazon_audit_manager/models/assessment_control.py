from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .control_comment import ControlComment, ControlCommentDict
from .enums.response import ResponseOrStr
from .enums.status_assessment_control import StatusAssessmentControlOrStr


class AssessmentControl(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier for the control."""

    name: Optional[str] = UNSET
    """The name of the control."""

    description: Optional[str] = UNSET
    """The description of the control."""

    status: Optional[StatusAssessmentControlOrStr] = UNSET
    """The status of the control."""

    response: Optional[ResponseOrStr] = UNSET
    """The response of the control."""

    comments: Optional[list[ControlComment]] = UNSET
    """The list of comments that's attached to the control."""

    evidence_sources: Optional[list[str]] = Field(default=UNSET, alias="evidenceSources")
    """The list of data sources for the evidence."""

    evidence_count: Optional[int] = Field(default=UNSET, alias="evidenceCount")
    """The amount of evidence that's collected for the control."""

    assessment_report_evidence_count: Optional[int] = Field(default=UNSET, alias="assessmentReportEvidenceCount")
    """The amount of evidence in the assessment report."""


class AssessmentControlDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAssessmentControlOrStr]
    response: NotRequired[ResponseOrStr]
    comments: NotRequired[list[ControlCommentDict]]
    evidence_sources: NotRequired[list[str]]
    evidence_count: NotRequired[int]
    assessment_report_evidence_count: NotRequired[int]
