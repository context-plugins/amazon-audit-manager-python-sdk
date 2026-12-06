from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """Specifies whether the control is a standard control or a custom control."""

    STANDARD = "Standard"
    CUSTOM = "Custom"
    CORE = "Core"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
