from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackfillStatus(str, Enum):
    """The current status of the evidence data backfill process. The backfill starts after you enable evidence finder.
    During this task, Audit Manager populates an event data store with your past two years’ worth of evidence data so
    that your evidence can be queried. NOT_STARTED means that the backfill hasn’t started yet. IN_PROGRESS means that
    the backfill is in progress. This can take up to 7 days to complete, depending on the amount of evidence data.
    COMPLETED means that the backfill is complete. All of your past evidence is now queryable."""

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


BackfillStatusOrStr: TypeAlias = Annotated[BackfillStatus | str, open_enum_validator(BackfillStatus)]
