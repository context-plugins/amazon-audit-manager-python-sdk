from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequestTypeAssessmentFrameworkShareRequestsRequest(str, Enum):
    """Specifies whether the share request is a sent request or a received request."""

    SENT = "SENT"
    RECEIVED = "RECEIVED"

    __str__ = str.__str__


RequestTypeAssessmentFrameworkShareRequestsRequestOrStr: TypeAlias = Annotated[
    RequestTypeAssessmentFrameworkShareRequestsRequest | str,
    open_enum_validator(RequestTypeAssessmentFrameworkShareRequestsRequest),
]
