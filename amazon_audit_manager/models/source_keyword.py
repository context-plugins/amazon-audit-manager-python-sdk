from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.keyword_input_type import KeywordInputTypeOrStr


class SourceKeyword(SdkBaseModel):
    keyword_input_type: Optional[KeywordInputTypeOrStr] = Field(default=UNSET, alias="keywordInputType")
    """The input method for the keyword. SELECT_FROM_LIST is used when mapping a data source for automated evidence.
    When keywordInputType is SELECT_FROM_LIST, a keyword must be selected to collect automated evidence. For example,
    this keyword can be a CloudTrail event name, a rule name for Config, a Security Hub CSPM control, or the name of an
    Amazon Web Services API call. UPLOAD_FILE and INPUT_TEXT are only used when mapping a data source for manual
    evidence. When keywordInputType is UPLOAD_FILE, a file must be uploaded as manual evidence. When keywordInputType is
    INPUT_TEXT, text must be entered a"""

    keyword_value: Optional[str] = Field(default=UNSET, alias="keywordValue")
    """The value of the keyword that's used when mapping a control data source. For example, this can be a CloudTrail
    event name, a rule name for Config, a Security Hub CSPM control, or the name of an Amazon Web Services API call. If
    you’re mapping a data source to a rule in Config, the keywordValue that you specify depends on the type of rule: For
    managed rules, you can use the rule identifier as the keywordValue. You can find the rule identifier from the list
    of Config managed rules. For some rules, the rule identifier is different from the rule name. For example, the rule
    name restricted-ssh has t"""


class SourceKeywordDict(TypedDict):
    keyword_input_type: NotRequired[KeywordInputTypeOrStr]
    keyword_value: NotRequired[str]
