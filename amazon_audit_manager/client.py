from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import Account
from .apis.assessmentframeworksharerequests import Assessmentframeworksharerequests
from .apis.assessments import Assessments
from .apis.controls import Controls
from .apis.delegations import Delegations
from .apis.evidence_api import EvidenceApi
from .apis.frameworks import Frameworks
from .apis.insights_api import InsightsApi
from .apis.operations import Operations
from .apis.reports import Reports
from .apis.settings_api import SettingsApi
from .apis.tags import Tags
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonAuditManagerClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonAuditManagerClient(BaseAmazonAuditManagerClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def account(self) -> Account:
        return Account(self._raw_client, self._server, self._auth)

    @cached_property
    def assessmentframeworksharerequests(self) -> Assessmentframeworksharerequests:
        return Assessmentframeworksharerequests(self._raw_client, self._server, self._auth)

    @cached_property
    def assessments(self) -> Assessments:
        return Assessments(self._raw_client, self._server, self._auth)

    @cached_property
    def controls(self) -> Controls:
        return Controls(self._raw_client, self._server, self._auth)

    @cached_property
    def delegations(self) -> Delegations:
        return Delegations(self._raw_client, self._server, self._auth)

    @cached_property
    def evidence_api(self) -> EvidenceApi:
        return EvidenceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def frameworks(self) -> Frameworks:
        return Frameworks(self._raw_client, self._server, self._auth)

    @cached_property
    def insights_api(self) -> InsightsApi:
        return InsightsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> Reports:
        return Reports(self._raw_client, self._server, self._auth)

    @cached_property
    def settings_api(self) -> SettingsApi:
        return SettingsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonAuditManagerClient
