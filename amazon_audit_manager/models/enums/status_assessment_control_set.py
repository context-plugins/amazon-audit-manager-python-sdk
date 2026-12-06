from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAssessmentControlSet(str, Enum):
    """The current status of the control set."""

    ACTIVE = "ACTIVE"
    UNDER_REVIEW = "UNDER_REVIEW"
    REVIEWED = "REVIEWED"

    __str__ = str.__str__


StatusAssessmentControlSetOrStr: TypeAlias = Annotated[
    StatusAssessmentControlSet | str, open_enum_validator(StatusAssessmentControlSet)
]
