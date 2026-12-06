from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.deregister_account_error import DeregisterAccountErrorBody, deregister_account_error_mapper
from ..errors.deregister_organization_admin_account_error import (
    DeregisterOrganizationAdminAccountErrorBody,
    deregister_organization_admin_account_error_mapper,
)
from ..errors.get_account_status_error import GetAccountStatusErrorBody, get_account_status_error_mapper
from ..errors.get_organization_admin_account_error import (
    GetOrganizationAdminAccountErrorBody,
    get_organization_admin_account_error_mapper,
)
from ..errors.register_account_error import RegisterAccountErrorBody, register_account_error_mapper
from ..errors.register_organization_admin_account_error import (
    RegisterOrganizationAdminAccountErrorBody,
    register_organization_admin_account_error_mapper,
)
from ..models.account_deregister_organization_admin_account_request import (
    AccountDeregisterOrganizationAdminAccountRequest,
    AccountDeregisterOrganizationAdminAccountRequestDict,
)
from ..models.account_register_account_request import AccountRegisterAccountRequest, AccountRegisterAccountRequestDict
from ..models.account_register_organization_admin_account_request import (
    AccountRegisterOrganizationAdminAccountRequest,
    AccountRegisterOrganizationAdminAccountRequestDict,
)
from ..models.deregister_account_response import DeregisterAccountResponse
from ..models.get_account_status_response import GetAccountStatusResponse
from ..models.get_organization_admin_account_response import GetOrganizationAdminAccountResponse
from ..models.register_account_response import RegisterAccountResponse
from ..models.register_organization_admin_account_response import RegisterOrganizationAdminAccountResponse
from ..server.server import Server


class Account:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountWithRawResponse(client, server, auth)

    def deregister_account(self, *, request_options: RequestOptionsOrDict | None = None) -> DeregisterAccountResponse:
        """Deregisters an account in Audit Manager. Before you deregister, you can use the UpdateSettings API operation
        to set your preferred data retention policy. By default, Audit Manager retains your data. If you want to delete
        your data, you can use the DeregistrationPolicy attribute to request the deletion of your data. For more
        information about data retention, see Data Protection in the Audit Manager User Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.deregister_account(request_options=request_options))

    def deregister_organization_admin_account(
        self,
        *,
        body: (
            AccountDeregisterOrganizationAdminAccountRequest
            | AccountDeregisterOrganizationAdminAccountRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the specified Amazon Web Services account as a delegated administrator for Audit Manager. When you
        remove a delegated administrator from your Audit Manager settings, you continue to have access to the evidence
        that you previously collected under that account. This is also the case when you deregister a delegated
        administrator from Organizations. However, Audit Manager stops collecting and attaching evidence to that
        delegated administrator account moving forward. Keep in mind the following cleanup task if you use evidence
        finder: Before you use your management account to remove a delegated administrator, make sure that the current
        delegated administrator account signs in to Audit Manager and disables evidence finder first. Disabling evidence
        finder automatically deletes the event data store that was created in their account when they enabled evidence
        finder. If this task isn’t completed, the event data store remains in their account. In this case, we recommend
        that the original delegated administrator goes to CloudTrail Lake and manually deletes the event data store.
        This cleanup task is necessary to ensure that you don't end up with multiple event data stores. Audit Manager

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.deregister_organization_admin_account(body=body, request_options=request_options)
        )

    def get_account_status(self, *, request_options: RequestOptionsOrDict | None = None) -> GetAccountStatusResponse:
        """Gets the registration status of an account in Audit Manager.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_account_status(request_options=request_options))

    def get_organization_admin_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetOrganizationAdminAccountResponse:
        """Gets the name of the delegated Amazon Web Services administrator account for a specified organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_organization_admin_account(request_options=request_options))

    def register_account(
        self,
        *,
        body: AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterAccountResponse:
        """Enables Audit Manager for the specified Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.register_account(body=body, request_options=request_options))

    def register_organization_admin_account(
        self,
        *,
        body: (
            AccountRegisterOrganizationAdminAccountRequest | AccountRegisterOrganizationAdminAccountRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterOrganizationAdminAccountResponse:
        """Enables an Amazon Web Services account within the organization as the delegated administrator for Audit
        Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.register_organization_admin_account(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AccountWithRawResponse:
        return self._with_raw_response


class AsyncAccount:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountWithRawResponse(client, server, auth)

    async def deregister_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeregisterAccountResponse:
        """Deregisters an account in Audit Manager. Before you deregister, you can use the UpdateSettings API operation
        to set your preferred data retention policy. By default, Audit Manager retains your data. If you want to delete
        your data, you can use the DeregistrationPolicy attribute to request the deletion of your data. For more
        information about data retention, see Data Protection in the Audit Manager User Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.deregister_account(request_options=request_options))

    async def deregister_organization_admin_account(
        self,
        *,
        body: (
            AccountDeregisterOrganizationAdminAccountRequest
            | AccountDeregisterOrganizationAdminAccountRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the specified Amazon Web Services account as a delegated administrator for Audit Manager. When you
        remove a delegated administrator from your Audit Manager settings, you continue to have access to the evidence
        that you previously collected under that account. This is also the case when you deregister a delegated
        administrator from Organizations. However, Audit Manager stops collecting and attaching evidence to that
        delegated administrator account moving forward. Keep in mind the following cleanup task if you use evidence
        finder: Before you use your management account to remove a delegated administrator, make sure that the current
        delegated administrator account signs in to Audit Manager and disables evidence finder first. Disabling evidence
        finder automatically deletes the event data store that was created in their account when they enabled evidence
        finder. If this task isn’t completed, the event data store remains in their account. In this case, we recommend
        that the original delegated administrator goes to CloudTrail Lake and manually deletes the event data store.
        This cleanup task is necessary to ensure that you don't end up with multiple event data stores. Audit Manager

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_organization_admin_account(
                body=body, request_options=request_options
            ),
        )

    async def get_account_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAccountStatusResponse:
        """Gets the registration status of an account in Audit Manager.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_account_status(request_options=request_options))

    async def get_organization_admin_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetOrganizationAdminAccountResponse:
        """Gets the name of the delegated Amazon Web Services administrator account for a specified organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_organization_admin_account(request_options=request_options))

    async def register_account(
        self,
        *,
        body: AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterAccountResponse:
        """Enables Audit Manager for the specified Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.register_account(body=body, request_options=request_options))

    async def register_organization_admin_account(
        self,
        *,
        body: (
            AccountRegisterOrganizationAdminAccountRequest | AccountRegisterOrganizationAdminAccountRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterOrganizationAdminAccountResponse:
        """Enables an Amazon Web Services account within the organization as the delegated administrator for Audit
        Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.register_organization_admin_account(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccountWithRawResponse:
        return self._with_raw_response


class AccountWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeregisterAccountResponse, DeregisterAccountErrorBody]:
        """Deregisters an account in Audit Manager. Before you deregister, you can use the UpdateSettings API operation
        to set your preferred data retention policy. By default, Audit Manager retains your data. If you want to delete
        your data, you can use the DeregistrationPolicy attribute to request the deletion of your data. For more
        information about data retention, see Data Protection in the Audit Manager User Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/deregisterAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeregisterAccountResponse],
            error_mapper=deregister_account_error_mapper,
            request_options=request_options,
        )

    def deregister_organization_admin_account(
        self,
        *,
        body: (
            AccountDeregisterOrganizationAdminAccountRequest
            | AccountDeregisterOrganizationAdminAccountRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeregisterOrganizationAdminAccountErrorBody]:
        """Removes the specified Amazon Web Services account as a delegated administrator for Audit Manager. When you
        remove a delegated administrator from your Audit Manager settings, you continue to have access to the evidence
        that you previously collected under that account. This is also the case when you deregister a delegated
        administrator from Organizations. However, Audit Manager stops collecting and attaching evidence to that
        delegated administrator account moving forward. Keep in mind the following cleanup task if you use evidence
        finder: Before you use your management account to remove a delegated administrator, make sure that the current
        delegated administrator account signs in to Audit Manager and disables evidence finder first. Disabling evidence
        finder automatically deletes the event data store that was created in their account when they enabled evidence
        finder. If this task isn’t completed, the event data store remains in their account. In this case, we recommend
        that the original delegated administrator goes to CloudTrail Lake and manually deletes the event data store.
        This cleanup task is necessary to ensure that you don't end up with multiple event data stores. Audit Manager

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/deregisterOrganizationAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountDeregisterOrganizationAdminAccountRequest
                    | AccountDeregisterOrganizationAdminAccountRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=deregister_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def get_account_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAccountStatusResponse, GetAccountStatusErrorBody]:
        """Gets the registration status of an account in Audit Manager.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/account/status"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAccountStatusResponse],
            error_mapper=get_account_status_error_mapper,
            request_options=request_options,
        )

    def get_organization_admin_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetOrganizationAdminAccountResponse, GetOrganizationAdminAccountErrorBody]:
        """Gets the name of the delegated Amazon Web Services administrator account for a specified organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/account/organizationAdminAccount"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetOrganizationAdminAccountResponse],
            error_mapper=get_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def register_account(
        self,
        *,
        body: AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterAccountResponse, RegisterAccountErrorBody]:
        """Enables Audit Manager for the specified Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/registerAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterAccountResponse],
            error_mapper=register_account_error_mapper,
            request_options=request_options,
        )

    def register_organization_admin_account(
        self,
        *,
        body: (
            AccountRegisterOrganizationAdminAccountRequest | AccountRegisterOrganizationAdminAccountRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterOrganizationAdminAccountResponse, RegisterOrganizationAdminAccountErrorBody]:
        """Enables an Amazon Web Services account within the organization as the delegated administrator for Audit
        Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/registerOrganizationAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountRegisterOrganizationAdminAccountRequest
                    | AccountRegisterOrganizationAdminAccountRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterOrganizationAdminAccountResponse],
            error_mapper=register_organization_admin_account_error_mapper,
            request_options=request_options,
        )


class AsyncAccountWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeregisterAccountResponse, DeregisterAccountErrorBody]:
        """Deregisters an account in Audit Manager. Before you deregister, you can use the UpdateSettings API operation
        to set your preferred data retention policy. By default, Audit Manager retains your data. If you want to delete
        your data, you can use the DeregistrationPolicy attribute to request the deletion of your data. For more
        information about data retention, see Data Protection in the Audit Manager User Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/deregisterAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeregisterAccountResponse],
            error_mapper=deregister_account_error_mapper,
            request_options=request_options,
        )

    async def deregister_organization_admin_account(
        self,
        *,
        body: (
            AccountDeregisterOrganizationAdminAccountRequest
            | AccountDeregisterOrganizationAdminAccountRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeregisterOrganizationAdminAccountErrorBody]:
        """Removes the specified Amazon Web Services account as a delegated administrator for Audit Manager. When you
        remove a delegated administrator from your Audit Manager settings, you continue to have access to the evidence
        that you previously collected under that account. This is also the case when you deregister a delegated
        administrator from Organizations. However, Audit Manager stops collecting and attaching evidence to that
        delegated administrator account moving forward. Keep in mind the following cleanup task if you use evidence
        finder: Before you use your management account to remove a delegated administrator, make sure that the current
        delegated administrator account signs in to Audit Manager and disables evidence finder first. Disabling evidence
        finder automatically deletes the event data store that was created in their account when they enabled evidence
        finder. If this task isn’t completed, the event data store remains in their account. In this case, we recommend
        that the original delegated administrator goes to CloudTrail Lake and manually deletes the event data store.
        This cleanup task is necessary to ensure that you don't end up with multiple event data stores. Audit Manager

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/deregisterOrganizationAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountDeregisterOrganizationAdminAccountRequest
                    | AccountDeregisterOrganizationAdminAccountRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=deregister_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def get_account_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAccountStatusResponse, GetAccountStatusErrorBody]:
        """Gets the registration status of an account in Audit Manager.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/account/status"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAccountStatusResponse],
            error_mapper=get_account_status_error_mapper,
            request_options=request_options,
        )

    async def get_organization_admin_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetOrganizationAdminAccountResponse, GetOrganizationAdminAccountErrorBody]:
        """Gets the name of the delegated Amazon Web Services administrator account for a specified organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/account/organizationAdminAccount"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetOrganizationAdminAccountResponse],
            error_mapper=get_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def register_account(
        self,
        *,
        body: AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterAccountResponse, RegisterAccountErrorBody]:
        """Enables Audit Manager for the specified Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/registerAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterAccountResponse],
            error_mapper=register_account_error_mapper,
            request_options=request_options,
        )

    async def register_organization_admin_account(
        self,
        *,
        body: (
            AccountRegisterOrganizationAdminAccountRequest | AccountRegisterOrganizationAdminAccountRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterOrganizationAdminAccountResponse, RegisterOrganizationAdminAccountErrorBody]:
        """Enables an Amazon Web Services account within the organization as the delegated administrator for Audit
        Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/account/registerOrganizationAdminAccount"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountRegisterOrganizationAdminAccountRequest
                    | AccountRegisterOrganizationAdminAccountRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterOrganizationAdminAccountResponse],
            error_mapper=register_organization_admin_account_error_mapper,
            request_options=request_options,
        )
