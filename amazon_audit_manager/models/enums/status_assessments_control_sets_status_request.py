from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAssessmentsControlSetsStatusRequest(str, Enum):
    """The status of the control set that's being updated."""

    ACTIVE = "ACTIVE"
    UNDER_REVIEW = "UNDER_REVIEW"
    REVIEWED = "REVIEWED"

    __str__ = str.__str__


StatusAssessmentsControlSetsStatusRequestOrStr: TypeAlias = Annotated[
    StatusAssessmentsControlSetsStatusRequest | str, open_enum_validator(StatusAssessmentsControlSetsStatusRequest)
]
