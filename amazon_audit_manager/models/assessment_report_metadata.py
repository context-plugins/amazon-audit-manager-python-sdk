from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_assessment_report_metadata import StatusAssessmentReportMetadataOrStr


class AssessmentReportMetadata(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the assessment report."""

    name: Optional[str] = UNSET
    """The name of the assessment report."""

    description: Optional[str] = UNSET
    """The description of the assessment report."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="assessmentId")
    """The unique identifier for the associated assessment."""

    assessment_name: Optional[str] = Field(default=UNSET, alias="assessmentName")
    """The name of the associated assessment."""

    author: Optional[str] = UNSET
    """The name of the user who created the assessment report."""

    status: Optional[StatusAssessmentReportMetadataOrStr] = UNSET
    """The current status of the assessment report."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Specifies when the assessment report was created."""


class AssessmentReportMetadataDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    assessment_id: NotRequired[str]
    assessment_name: NotRequired[str]
    author: NotRequired[str]
    status: NotRequired[StatusAssessmentReportMetadataOrStr]
    creation_time: NotRequired[RFC3339DateTime]
