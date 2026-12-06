from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_variant_fmevrk import StatusVariantFmevrkOrStr


class AssessmentsStatusRequest(SdkBaseModel):
    status: StatusVariantFmevrkOrStr
    """The current status of the assessment."""


class AssessmentsStatusRequestDict(TypedDict):
    status: StatusVariantFmevrkOrStr
