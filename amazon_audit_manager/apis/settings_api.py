from __future__ import annotations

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
from ..errors.get_settings_error import GetSettingsErrorBody, get_settings_error_mapper
from ..errors.update_settings_error import UpdateSettingsErrorBody, update_settings_error_mapper
from ..models.enums.attribute import AttributeOrStr
from ..models.get_settings_response import GetSettingsResponse
from ..models.settings_request import SettingsRequest, SettingsRequestDict
from ..models.update_settings_response import UpdateSettingsResponse
from ..server.server import Server


class SettingsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SettingsApiWithRawResponse(client, server, auth)

    def get_settings(
        self, attribute: AttributeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSettingsResponse:
        """Gets the settings for a specified Amazon Web Services account.

        Args:
            attribute: The list of setting attribute enum values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ``error`` is ``AccessDeniedException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_settings(attribute, request_options=request_options))

    def update_settings(
        self,
        *,
        body: SettingsRequest | SettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSettingsResponse:
        """Updates Audit Manager settings for the current account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_settings(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SettingsApiWithRawResponse:
        return self._with_raw_response


class AsyncSettingsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSettingsApiWithRawResponse(client, server, auth)

    async def get_settings(
        self, attribute: AttributeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSettingsResponse:
        """Gets the settings for a specified Amazon Web Services account.

        Args:
            attribute: The list of setting attribute enum values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ``error`` is ``AccessDeniedException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_settings(attribute, request_options=request_options))

    async def update_settings(
        self,
        *,
        body: SettingsRequest | SettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSettingsResponse:
        """Updates Audit Manager settings for the current account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_settings(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSettingsApiWithRawResponse:
        return self._with_raw_response


class SettingsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_settings(
        self, attribute: AttributeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSettingsResponse, GetSettingsErrorBody]:
        """Gets the settings for a specified Amazon Web Services account.

        Args:
            attribute: The list of setting attribute enum values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/settings/{attribute}"),
            path_params=[param[AttributeOrStr]("attribute", attribute)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSettingsResponse],
            error_mapper=get_settings_error_mapper,
            request_options=request_options,
        )

    def update_settings(
        self,
        *,
        body: SettingsRequest | SettingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSettingsResponse, UpdateSettingsErrorBody]:
        """Updates Audit Manager settings for the current account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SettingsRequest | SettingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSettingsResponse],
            error_mapper=update_settings_error_mapper,
            request_options=request_options,
        )


class AsyncSettingsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_settings(
        self, attribute: AttributeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSettingsResponse, GetSettingsErrorBody]:
        """Gets the settings for a specified Amazon Web Services account.

        Args:
            attribute: The list of setting attribute enum values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/settings/{attribute}"),
            path_params=[param[AttributeOrStr]("attribute", attribute)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSettingsResponse],
            error_mapper=get_settings_error_mapper,
            request_options=request_options,
        )

    async def update_settings(
        self,
        *,
        body: SettingsRequest | SettingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSettingsResponse, UpdateSettingsErrorBody]:
        """Updates Audit Manager settings for the current account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SettingsRequest | SettingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSettingsResponse],
            error_mapper=update_settings_error_mapper,
            request_options=request_options,
        )
