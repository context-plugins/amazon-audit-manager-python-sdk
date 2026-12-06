from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAssessmentControl(str, Enum):
    """The status of the control."""

    UNDER_REVIEW = "UNDER_REVIEW"
    REVIEWED = "REVIEWED"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAssessmentControlOrStr: TypeAlias = Annotated[
    StatusAssessmentControl | str, open_enum_validator(StatusAssessmentControl)
]
