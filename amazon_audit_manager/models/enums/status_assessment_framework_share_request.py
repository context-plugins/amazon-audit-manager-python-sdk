from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAssessmentFrameworkShareRequest(str, Enum):
    """The status of the share request."""

    ACTIVE = "ACTIVE"
    REPLICATING = "REPLICATING"
    SHARED = "SHARED"
    EXPIRING = "EXPIRING"
    FAILED = "FAILED"
    EXPIRED = "EXPIRED"
    DECLINED = "DECLINED"
    REVOKED = "REVOKED"

    __str__ = str.__str__


StatusAssessmentFrameworkShareRequestOrStr: TypeAlias = Annotated[
    StatusAssessmentFrameworkShareRequest | str, open_enum_validator(StatusAssessmentFrameworkShareRequest)
]
