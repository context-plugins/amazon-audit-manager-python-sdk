from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_frequency import SourceFrequencyOrStr
from .enums.source_set_up_option import SourceSetUpOptionOrStr
from .enums.source_type import SourceTypeOrStr
from .source_keyword import SourceKeyword, SourceKeywordDict


class ControlMappingSource(SdkBaseModel):
    source_id: Optional[str] = Field(default=UNSET, alias="sourceId")
    """The unique identifier for the source."""

    source_name: Optional[str] = Field(default=UNSET, alias="sourceName")
    """The name of the source."""

    source_description: Optional[str] = Field(default=UNSET, alias="sourceDescription")
    """The description of the source."""

    source_set_up_option: Optional[SourceSetUpOptionOrStr] = Field(default=UNSET, alias="sourceSetUpOption")
    """The setup option for the data source. This option reflects if the evidence collection method is automated or
    manual. If you don’t provide a value for sourceSetUpOption, Audit Manager automatically infers and populates the
    correct value based on the sourceType that you specify."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="sourceType")
    """Specifies which type of data source is used to collect evidence. The source can be an individual data source
    type, such as AWS_Cloudtrail, AWS_Config, AWS_Security_Hub, AWS_API_Call, or MANUAL. The source can also be a
    managed grouping of data sources, such as a Core_Control or a Common_Control."""

    source_keyword: Optional[SourceKeyword] = Field(default=UNSET, alias="sourceKeyword")
    source_frequency: Optional[SourceFrequencyOrStr] = Field(default=UNSET, alias="sourceFrequency")
    """Specifies how often evidence is collected from the control mapping source."""

    troubleshooting_text: Optional[str] = Field(default=UNSET, alias="troubleshootingText")
    """The instructions for troubleshooting the control."""


class ControlMappingSourceDict(TypedDict):
    source_id: NotRequired[str]
    source_name: NotRequired[str]
    source_description: NotRequired[str]
    source_set_up_option: NotRequired[SourceSetUpOptionOrStr]
    source_type: NotRequired[SourceTypeOrStr]
    source_keyword: NotRequired[SourceKeywordDict]
    source_frequency: NotRequired[SourceFrequencyOrStr]
    troubleshooting_text: NotRequired[str]
