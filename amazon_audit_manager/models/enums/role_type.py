from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleType(str, Enum):
    """The type of customer persona. In CreateAssessment, roleType can only be PROCESS_OWNER. In UpdateSettings,
    roleType can only be PROCESS_OWNER. In BatchCreateDelegationByAssessment, roleType can only be RESOURCE_OWNER."""

    PROCESS_OWNER = "PROCESS_OWNER"
    RESOURCE_OWNER = "RESOURCE_OWNER"

    __str__ = str.__str__


RoleTypeOrStr: TypeAlias = Annotated[RoleType | str, open_enum_validator(RoleType)]
