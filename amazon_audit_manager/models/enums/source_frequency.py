from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceFrequency(str, Enum):
    """Specifies how often evidence is collected from the control mapping source."""

    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


SourceFrequencyOrStr: TypeAlias = Annotated[SourceFrequency | str, open_enum_validator(SourceFrequency)]
