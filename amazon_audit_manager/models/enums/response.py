from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Response(str, Enum):
    """The response of the control."""

    MANUAL = "MANUAL"
    AUTOMATE = "AUTOMATE"
    DEFER = "DEFER"
    IGNORE = "IGNORE"

    __str__ = str.__str__


ResponseOrStr: TypeAlias = Annotated[Response | str, open_enum_validator(Response)]
