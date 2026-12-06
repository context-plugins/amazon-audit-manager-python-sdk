from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssessmentsReportsRequest(SdkBaseModel):
    name: str
    """The name of the new assessment report."""

    description: Optional[str] = UNSET
    """The description of the assessment report."""

    query_statement: Optional[str] = Field(default=UNSET, alias="queryStatement")
    """A SQL statement that represents an evidence finder query. Provide this parameter when you want to generate an
    assessment report from the results of an evidence finder search query. When you use this parameter, Audit Manager
    generates a one-time report using only the evidence from the query output. This report does not include any
    assessment evidence that was manually added to a report using the console, or associated with a report using the
    API. To use this parameter, the enablementStatus of evidence finder must be ENABLED. For examples and help resolving
    queryStatement validation exceptions,"""


class AssessmentsReportsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    query_statement: NotRequired[str]
