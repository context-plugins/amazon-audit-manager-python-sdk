from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import AsyncAccount
from .apis.assessmentframeworksharerequests import AsyncAssessmentframeworksharerequests
from .apis.assessments import AsyncAssessments
from .apis.controls import AsyncControls
from .apis.delegations import AsyncDelegations
from .apis.evidence_api import AsyncEvidenceApi
from .apis.frameworks import AsyncFrameworks
from .apis.insights_api import AsyncInsightsApi
from .apis.operations import AsyncOperations
from .apis.reports import AsyncReports
from .apis.settings_api import AsyncSettingsApi
from .apis.tags import AsyncTags
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonAuditManagerClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonAuditManagerClient(BaseAmazonAuditManagerClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonAuditManagerClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_AUDIT_MANAGER_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def account(self) -> AsyncAccount:
        return AsyncAccount(self._raw_client, self._server, self._auth)

    @cached_property
    def assessmentframeworksharerequests(self) -> AsyncAssessmentframeworksharerequests:
        return AsyncAssessmentframeworksharerequests(self._raw_client, self._server, self._auth)

    @cached_property
    def assessments(self) -> AsyncAssessments:
        return AsyncAssessments(self._raw_client, self._server, self._auth)

    @cached_property
    def controls(self) -> AsyncControls:
        return AsyncControls(self._raw_client, self._server, self._auth)

    @cached_property
    def delegations(self) -> AsyncDelegations:
        return AsyncDelegations(self._raw_client, self._server, self._auth)

    @cached_property
    def evidence_api(self) -> AsyncEvidenceApi:
        return AsyncEvidenceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def frameworks(self) -> AsyncFrameworks:
        return AsyncFrameworks(self._raw_client, self._server, self._auth)

    @cached_property
    def insights_api(self) -> AsyncInsightsApi:
        return AsyncInsightsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> AsyncReports:
        return AsyncReports(self._raw_client, self._server, self._auth)

    @cached_property
    def settings_api(self) -> AsyncSettingsApi:
        return AsyncSettingsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonAuditManagerClient
