from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAssessmentReportMetadata(str, Enum):
    """The current status of the assessment report."""

    COMPLETE = "COMPLETE"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAssessmentReportMetadataOrStr: TypeAlias = Annotated[
    StatusAssessmentReportMetadata | str, open_enum_validator(StatusAssessmentReportMetadata)
]
