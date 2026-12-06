from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeControl(str, Enum):
    """Specifies whether the control is a standard control or a custom control."""

    STANDARD = "Standard"
    CUSTOM = "Custom"
    CORE = "Core"

    __str__ = str.__str__


TypeControlOrStr: TypeAlias = Annotated[TypeControl | str, open_enum_validator(TypeControl)]
