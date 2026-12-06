from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFramework(str, Enum):
    """Specifies whether the framework is a standard framework or a custom framework."""

    STANDARD = "Standard"
    CUSTOM = "Custom"

    __str__ = str.__str__


TypeFrameworkOrStr: TypeAlias = Annotated[TypeFramework | str, open_enum_validator(TypeFramework)]
