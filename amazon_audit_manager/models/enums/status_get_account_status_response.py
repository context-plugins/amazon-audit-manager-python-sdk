from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetAccountStatusResponse(str, Enum):
    """The status of the Amazon Web Services account."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


StatusGetAccountStatusResponseOrStr: TypeAlias = Annotated[
    StatusGetAccountStatusResponse | str, open_enum_validator(StatusGetAccountStatusResponse)
]
