from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeywordInputType(str, Enum):
    """The input method for the keyword. SELECT_FROM_LIST is used when mapping a data source for automated evidence.
    When keywordInputType is SELECT_FROM_LIST, a keyword must be selected to collect automated evidence. For example,
    this keyword can be a CloudTrail event name, a rule name for Config, a Security Hub CSPM control, or the name of an
    Amazon Web Services API call. UPLOAD_FILE and INPUT_TEXT are only used when mapping a data source for manual
    evidence. When keywordInputType is UPLOAD_FILE, a file must be uploaded as manual evidence. When keywordInputType is
    INPUT_TEXT, text must be entered a"""

    SELECT_FROM_LIST = "SELECT_FROM_LIST"
    UPLOAD_FILE = "UPLOAD_FILE"
    INPUT_TEXT = "INPUT_TEXT"

    __str__ = str.__str__


KeywordInputTypeOrStr: TypeAlias = Annotated[KeywordInputType | str, open_enum_validator(KeywordInputType)]
