from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_framework import AssessmentFramework, AssessmentFrameworkDict
from .assessment_metadata import AssessmentMetadata, AssessmentMetadataDict
from .aws_account import AwsAccount, AwsAccountDict


class Assessment(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the assessment."""

    aws_account: Optional[AwsAccount] = Field(default=UNSET, alias="awsAccount")
    metadata: Optional[AssessmentMetadata] = UNSET
    framework: Optional[AssessmentFramework] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """The tags that are associated with the assessment."""


class AssessmentDict(TypedDict):
    arn: NotRequired[str]
    aws_account: NotRequired[AwsAccountDict]
    metadata: NotRequired[AssessmentMetadataDict]
    framework: NotRequired[AssessmentFrameworkDict]
    tags: NotRequired[dict[str, str]]
