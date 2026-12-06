from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDelegation(str, Enum):
    """The status of the delegation."""

    IN_PROGRESS = "IN_PROGRESS"
    UNDER_REVIEW = "UNDER_REVIEW"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


StatusDelegationOrStr: TypeAlias = Annotated[StatusDelegation | str, open_enum_validator(StatusDelegation)]
