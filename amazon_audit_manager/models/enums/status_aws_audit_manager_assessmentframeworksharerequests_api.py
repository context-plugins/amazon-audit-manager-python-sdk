from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsAuditManagerAssessmentframeworksharerequestsApi(str, Enum):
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


StatusAwsAuditManagerAssessmentframeworksharerequestsApiOrStr: TypeAlias = Annotated[
    StatusAwsAuditManagerAssessmentframeworksharerequestsApi | str,
    open_enum_validator(StatusAwsAuditManagerAssessmentframeworksharerequestsApi),
]
