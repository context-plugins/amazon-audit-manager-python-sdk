from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRegisterAccountResponse(str, Enum):
    """The status of the account registration request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


StatusRegisterAccountResponseOrStr: TypeAlias = Annotated[
    StatusRegisterAccountResponse | str, open_enum_validator(StatusRegisterAccountResponse)
]
