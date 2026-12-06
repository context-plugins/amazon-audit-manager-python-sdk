from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State(str, Enum):
    """The state of the control. The END_OF_SUPPORT state is applicable to standard controls only. This state indicates
    that the standard control can still be used to collect evidence, but Audit Manager is no longer updating or
    maintaining that control."""

    ACTIVE = "ACTIVE"
    END_OF_SUPPORT = "END_OF_SUPPORT"

    __str__ = str.__str__


StateOrStr: TypeAlias = Annotated[State | str, open_enum_validator(State)]
