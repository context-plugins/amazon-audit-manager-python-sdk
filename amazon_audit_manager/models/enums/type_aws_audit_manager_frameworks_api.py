from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsAuditManagerFrameworksApi(str, Enum):
    """The framework type, such as a standard framework or a custom framework."""

    STANDARD = "Standard"
    CUSTOM = "Custom"

    __str__ = str.__str__


TypeAwsAuditManagerFrameworksApiOrStr: TypeAlias = Annotated[
    TypeAwsAuditManagerFrameworksApi | str, open_enum_validator(TypeAwsAuditManagerFrameworksApi)
]
