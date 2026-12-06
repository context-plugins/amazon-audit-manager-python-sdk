from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Attribute(str, Enum):
    ALL = "ALL"
    IS_AWS_ORG_ENABLED = "IS_AWS_ORG_ENABLED"
    SNS_TOPIC = "SNS_TOPIC"
    DEFAULT_ASSESSMENT_REPORTS_DESTINATION = "DEFAULT_ASSESSMENT_REPORTS_DESTINATION"
    DEFAULT_PROCESS_OWNERS = "DEFAULT_PROCESS_OWNERS"
    EVIDENCE_FINDER_ENABLEMENT = "EVIDENCE_FINDER_ENABLEMENT"
    DEREGISTRATION_POLICY = "DEREGISTRATION_POLICY"
    DEFAULT_EXPORT_DESTINATION = "DEFAULT_EXPORT_DESTINATION"

    __str__ = str.__str__


AttributeOrStr: TypeAlias = Annotated[Attribute | str, open_enum_validator(Attribute)]
