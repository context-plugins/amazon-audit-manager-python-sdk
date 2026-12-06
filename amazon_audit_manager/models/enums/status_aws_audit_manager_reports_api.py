from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsAuditManagerReportsApi(str, Enum):
    """The current status of the specified assessment report."""

    COMPLETE = "COMPLETE"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsAuditManagerReportsApiOrStr: TypeAlias = Annotated[
    StatusAwsAuditManagerReportsApi | str, open_enum_validator(StatusAwsAuditManagerReportsApi)
]
