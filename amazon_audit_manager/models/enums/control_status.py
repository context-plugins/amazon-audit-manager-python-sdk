from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ControlStatus(str, Enum):
    """The status of the control."""

    UNDER_REVIEW = "UNDER_REVIEW"
    REVIEWED = "REVIEWED"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


ControlStatusOrStr: TypeAlias = Annotated[ControlStatus | str, open_enum_validator(ControlStatus)]
