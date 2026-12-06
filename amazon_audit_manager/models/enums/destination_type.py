from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationType(str, Enum):
    """The destination type, such as Amazon S3."""

    S3 = "S3"

    __str__ = str.__str__


DestinationTypeOrStr: TypeAlias = Annotated[DestinationType | str, open_enum_validator(DestinationType)]
