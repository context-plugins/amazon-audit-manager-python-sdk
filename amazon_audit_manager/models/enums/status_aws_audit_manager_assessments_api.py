from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsAuditManagerAssessmentsApi(str, Enum):
    """The overall status of the assessment."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAwsAuditManagerAssessmentsApiOrStr: TypeAlias = Annotated[
    StatusAwsAuditManagerAssessmentsApi | str, open_enum_validator(StatusAwsAuditManagerAssessmentsApi)
]
