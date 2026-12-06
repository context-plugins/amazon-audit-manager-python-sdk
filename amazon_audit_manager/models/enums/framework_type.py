from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FrameworkType(str, Enum):
    STANDARD = "Standard"
    CUSTOM = "Custom"

    __str__ = str.__str__


FrameworkTypeOrStr: TypeAlias = Annotated[FrameworkType | str, open_enum_validator(FrameworkType)]
