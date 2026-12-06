from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ObjectType(str, Enum):
    """The object that was changed, such as an assessment, control, or control set."""

    ASSESSMENT = "ASSESSMENT"
    CONTROL_SET = "CONTROL_SET"
    CONTROL = "CONTROL"
    DELEGATION = "DELEGATION"
    ASSESSMENT_REPORT = "ASSESSMENT_REPORT"

    __str__ = str.__str__


ObjectTypeOrStr: TypeAlias = Annotated[ObjectType | str, open_enum_validator(ObjectType)]
