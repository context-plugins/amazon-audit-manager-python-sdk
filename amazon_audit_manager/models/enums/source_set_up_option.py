from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceSetUpOption(str, Enum):
    """The setup option for the data source. This option reflects if the evidence collection method is automated or
    manual. If you don’t provide a value for sourceSetUpOption, Audit Manager automatically infers and populates the
    correct value based on the sourceType that you specify."""

    SYSTEM_CONTROLS_MAPPING = "System_Controls_Mapping"
    PROCEDURAL_CONTROLS_MAPPING = "Procedural_Controls_Mapping"

    __str__ = str.__str__


SourceSetUpOptionOrStr: TypeAlias = Annotated[SourceSetUpOption | str, open_enum_validator(SourceSetUpOption)]
