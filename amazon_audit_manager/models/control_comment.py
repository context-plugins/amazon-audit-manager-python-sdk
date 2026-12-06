from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ControlComment(SdkBaseModel):
    author_name: Optional[str] = Field(default=UNSET, alias="authorName")
    """The name of the user who authored the comment."""

    comment_body: Optional[str] = Field(default=UNSET, alias="commentBody")
    """The body text of a control comment."""

    posted_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="postedDate")
    """The time when the comment was posted."""


class ControlCommentDict(TypedDict):
    author_name: NotRequired[str]
    comment_body: NotRequired[str]
    posted_date: NotRequired[RFC3339DateTime]
