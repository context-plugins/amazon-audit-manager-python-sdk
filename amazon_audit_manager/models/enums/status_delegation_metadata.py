from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDelegationMetadata(str, Enum):
    """The current status of the delegation."""

    IN_PROGRESS = "IN_PROGRESS"
    UNDER_REVIEW = "UNDER_REVIEW"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


StatusDelegationMetadataOrStr: TypeAlias = Annotated[
    StatusDelegationMetadata | str, open_enum_validator(StatusDelegationMetadata)
]
