from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_account import AwsAccount, AwsAccountDict
from .aws_service import AwsService, AwsServiceDict


class Scope(SdkBaseModel):
    aws_accounts: Optional[list[AwsAccount]] = Field(default=UNSET, alias="awsAccounts")
    """The Amazon Web Services accounts that are included in the scope of the assessment."""

    aws_services: Optional[list[AwsService]] = Field(default=UNSET, alias="awsServices")
    """The Amazon Web Services services that are included in the scope of the assessment. This API parameter is no
    longer supported. If you use this parameter to specify one or more Amazon Web Services services, Audit Manager
    ignores this input. Instead, the value for awsServices will show as empty."""


class ScopeDict(TypedDict):
    aws_accounts: NotRequired[list[AwsAccountDict]]
    aws_services: NotRequired[list[AwsServiceDict]]
