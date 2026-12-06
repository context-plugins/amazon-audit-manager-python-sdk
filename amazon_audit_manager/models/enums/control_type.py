from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ControlType(str, Enum):
    STANDARD = "Standard"
    CUSTOM = "Custom"
    CORE = "Core"

    __str__ = str.__str__


ControlTypeOrStr: TypeAlias = Annotated[ControlType | str, open_enum_validator(ControlType)]
