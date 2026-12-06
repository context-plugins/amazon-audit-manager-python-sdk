from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListAssessments(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusListAssessmentsOrStr: TypeAlias = Annotated[
    StatusListAssessments | str, open_enum_validator(StatusListAssessments)
]
