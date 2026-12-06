from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnablementStatus(str, Enum):
    """The current status of the evidence finder feature and the related event data store. ENABLE_IN_PROGRESS means that
    you requested to enable evidence finder. An event data store is currently being created to support evidence finder
    queries. ENABLED means that an event data store was successfully created and evidence finder is enabled. We
    recommend that you wait 7 days until the event data store is backfilled with your past two years’ worth of evidence
    data. You can use evidence finder in the meantime, but not all data might be available until the backfill is
    complete. DISABLE_IN_PROGRESS means th"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLE_IN_PROGRESS = "ENABLE_IN_PROGRESS"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"

    __str__ = str.__str__


EnablementStatusOrStr: TypeAlias = Annotated[EnablementStatus | str, open_enum_validator(EnablementStatus)]
