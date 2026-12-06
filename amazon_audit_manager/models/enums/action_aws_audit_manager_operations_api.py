from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAwsAuditManagerOperationsApi(str, Enum):
    """The action that was performed."""

    CREATE = "CREATE"
    UPDATE_METADATA = "UPDATE_METADATA"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DELETE = "DELETE"
    UNDER_REVIEW = "UNDER_REVIEW"
    REVIEWED = "REVIEWED"
    IMPORT_EVIDENCE = "IMPORT_EVIDENCE"

    __str__ = str.__str__


ActionAwsAuditManagerOperationsApiOrStr: TypeAlias = Annotated[
    ActionAwsAuditManagerOperationsApi | str, open_enum_validator(ActionAwsAuditManagerOperationsApi)
]
