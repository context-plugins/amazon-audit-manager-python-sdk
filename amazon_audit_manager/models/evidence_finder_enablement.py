from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.backfill_status import BackfillStatusOrStr
from .enums.enablement_status import EnablementStatusOrStr


class EvidenceFinderEnablement(SdkBaseModel):
    event_data_store_arn: Optional[str] = Field(default=UNSET, alias="eventDataStoreArn")
    """The Amazon Resource Name (ARN) of the CloudTrail Lake event data store that’s used by evidence finder. The event
    data store is the lake of evidence data that evidence finder runs queries against."""

    enablement_status: Optional[EnablementStatusOrStr] = Field(default=UNSET, alias="enablementStatus")
    """The current status of the evidence finder feature and the related event data store. ENABLE_IN_PROGRESS means that
    you requested to enable evidence finder. An event data store is currently being created to support evidence finder
    queries. ENABLED means that an event data store was successfully created and evidence finder is enabled. We
    recommend that you wait 7 days until the event data store is backfilled with your past two years’ worth of evidence
    data. You can use evidence finder in the meantime, but not all data might be available until the backfill is
    complete. DISABLE_IN_PROGRESS means th"""

    backfill_status: Optional[BackfillStatusOrStr] = Field(default=UNSET, alias="backfillStatus")
    """The current status of the evidence data backfill process. The backfill starts after you enable evidence finder.
    During this task, Audit Manager populates an event data store with your past two years’ worth of evidence data so
    that your evidence can be queried. NOT_STARTED means that the backfill hasn’t started yet. IN_PROGRESS means that
    the backfill is in progress. This can take up to 7 days to complete, depending on the amount of evidence data.
    COMPLETED means that the backfill is complete. All of your past evidence is now queryable."""

    error: Optional[str] = UNSET
    """Represents any errors that occurred when enabling or disabling evidence finder."""


class EvidenceFinderEnablementDict(TypedDict):
    event_data_store_arn: NotRequired[str]
    enablement_status: NotRequired[EnablementStatusOrStr]
    backfill_status: NotRequired[BackfillStatusOrStr]
    error: NotRequired[str]
