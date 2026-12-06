from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_assessments_control_sets_status_request import StatusAssessmentsControlSetsStatusRequestOrStr


class AssessmentsControlSetsStatusRequest(SdkBaseModel):
    status: StatusAssessmentsControlSetsStatusRequestOrStr
    """The status of the control set that's being updated."""

    comment: str
    """The comment that's related to the status update."""


class AssessmentsControlSetsStatusRequestDict(TypedDict):
    status: StatusAssessmentsControlSetsStatusRequestOrStr
    comment: str
