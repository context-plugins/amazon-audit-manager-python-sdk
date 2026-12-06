from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    AWS_CLOUDTRAIL = "AWS_Cloudtrail"
    AWS_CONFIG = "AWS_Config"
    AWS_SECURITY_HUB = "AWS_Security_Hub"
    AWS_API_CALL = "AWS_API_Call"
    MANUAL = "MANUAL"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
