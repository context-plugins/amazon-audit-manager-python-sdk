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
from ..errors.create_assessment_framework_error import (
    CreateAssessmentFrameworkErrorBody,
    create_assessment_framework_error_mapper,
)
from ..errors.delete_assessment_framework_error import (
    DeleteAssessmentFrameworkErrorBody,
    delete_assessment_framework_error_mapper,
)
from ..errors.get_assessment_framework_error import (
    GetAssessmentFrameworkErrorBody,
    get_assessment_framework_error_mapper,
)
from ..errors.list_assessment_frameworks_error import (
    ListAssessmentFrameworksErrorBody,
    list_assessment_frameworks_error_mapper,
)
from ..errors.update_assessment_framework_error import (
    UpdateAssessmentFrameworkErrorBody,
    update_assessment_framework_error_mapper,
)
from ..models.assessment_frameworks_request import AssessmentFrameworksRequest, AssessmentFrameworksRequestDict
from ..models.assessment_frameworks_request_update_assessment_framework import (
    AssessmentFrameworksRequestUpdateAssessmentFramework,
    AssessmentFrameworksRequestUpdateAssessmentFrameworkDict,
)
from ..models.create_assessment_framework_response import CreateAssessmentFrameworkResponse
from ..models.enums.framework_type import FrameworkTypeOrStr
from ..models.get_assessment_framework_response import GetAssessmentFrameworkResponse
from ..models.list_assessment_frameworks_response import ListAssessmentFrameworksResponse
from ..models.update_assessment_framework_response import UpdateAssessmentFrameworkResponse
from ..server.server import Server


class Frameworks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FrameworksWithRawResponse(client, server, auth)

    def create_assessment_framework(
        self,
        *,
        body: AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAssessmentFrameworkResponse:
        """Creates a custom framework in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_assessment_framework(body=body, request_options=request_options))

    def delete_assessment_framework(
        self, framework_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom framework in Audit Manager.

        Args:
            framework_id: The identifier for the custom framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_assessment_framework(framework_id, request_options=request_options)
        )

    def get_assessment_framework(
        self, framework_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAssessmentFrameworkResponse:
        """Gets information about a specified framework.

        Args:
            framework_id: The identifier for the framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_assessment_framework(framework_id, request_options=request_options))

    def list_assessment_frameworks(
        self,
        framework_type: FrameworkTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssessmentFrameworksResponse:
        """Returns a list of the frameworks that are available in the Audit Manager framework library.

        Args:
            framework_type: The type of framework, such as a standard framework or a custom framework.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_assessment_frameworks(
                framework_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_assessment_framework(
        self,
        framework_id: str,
        *,
        body: (
            AssessmentFrameworksRequestUpdateAssessmentFramework
            | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentFrameworkResponse:
        """Updates a custom framework in Audit Manager.

        Args:
            framework_id: The unique identifier for the framework.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_assessment_framework(
                framework_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> FrameworksWithRawResponse:
        return self._with_raw_response


class AsyncFrameworks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFrameworksWithRawResponse(client, server, auth)

    async def create_assessment_framework(
        self,
        *,
        body: AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAssessmentFrameworkResponse:
        """Creates a custom framework in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_assessment_framework(body=body, request_options=request_options)
        )

    async def delete_assessment_framework(
        self, framework_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom framework in Audit Manager.

        Args:
            framework_id: The identifier for the custom framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_assessment_framework(framework_id, request_options=request_options)
        )

    async def get_assessment_framework(
        self, framework_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAssessmentFrameworkResponse:
        """Gets information about a specified framework.

        Args:
            framework_id: The identifier for the framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_assessment_framework(framework_id, request_options=request_options)
        )

    async def list_assessment_frameworks(
        self,
        framework_type: FrameworkTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssessmentFrameworksResponse:
        """Returns a list of the frameworks that are available in the Audit Manager framework library.

        Args:
            framework_type: The type of framework, such as a standard framework or a custom framework.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_assessment_frameworks(
                framework_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_assessment_framework(
        self,
        framework_id: str,
        *,
        body: (
            AssessmentFrameworksRequestUpdateAssessmentFramework
            | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentFrameworkResponse:
        """Updates a custom framework in Audit Manager.

        Args:
            framework_id: The unique identifier for the framework.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_assessment_framework(
                framework_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFrameworksWithRawResponse:
        return self._with_raw_response


class FrameworksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_assessment_framework(
        self,
        *,
        body: AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssessmentFrameworkResponse, CreateAssessmentFrameworkErrorBody]:
        """Creates a custom framework in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessmentFrameworks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAssessmentFrameworkResponse],
            error_mapper=create_assessment_framework_error_mapper,
            request_options=request_options,
        )

    def delete_assessment_framework(
        self, framework_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssessmentFrameworkErrorBody]:
        """Deletes a custom framework in Audit Manager.

        Args:
            framework_id: The identifier for the custom framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}"),
            path_params=[param[str]("frameworkId", framework_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_framework_error_mapper,
            request_options=request_options,
        )

    def get_assessment_framework(
        self, framework_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssessmentFrameworkResponse, GetAssessmentFrameworkErrorBody]:
        """Gets information about a specified framework.

        Args:
            framework_id: The identifier for the framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}"),
            path_params=[param[str]("frameworkId", framework_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssessmentFrameworkResponse],
            error_mapper=get_assessment_framework_error_mapper,
            request_options=request_options,
        )

    def list_assessment_frameworks(
        self,
        framework_type: FrameworkTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentFrameworksResponse, ListAssessmentFrameworksErrorBody]:
        """Returns a list of the frameworks that are available in the Audit Manager framework library.

        Args:
            framework_type: The type of framework, such as a standard framework or a custom framework.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentFrameworks"),
            query_params=[
                param[FrameworkTypeOrStr]("frameworkType", framework_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssessmentFrameworksResponse],
            error_mapper=list_assessment_frameworks_error_mapper,
            request_options=request_options,
        )

    def update_assessment_framework(
        self,
        framework_id: str,
        *,
        body: (
            AssessmentFrameworksRequestUpdateAssessmentFramework
            | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentFrameworkResponse, UpdateAssessmentFrameworkErrorBody]:
        """Updates a custom framework in Audit Manager.

        Args:
            framework_id: The unique identifier for the framework.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}"),
            path_params=[param[str]("frameworkId", framework_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentFrameworksRequestUpdateAssessmentFramework
                    | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssessmentFrameworkResponse],
            error_mapper=update_assessment_framework_error_mapper,
            request_options=request_options,
        )


class AsyncFrameworksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_assessment_framework(
        self,
        *,
        body: AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssessmentFrameworkResponse, CreateAssessmentFrameworkErrorBody]:
        """Creates a custom framework in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessmentFrameworks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAssessmentFrameworkResponse],
            error_mapper=create_assessment_framework_error_mapper,
            request_options=request_options,
        )

    async def delete_assessment_framework(
        self, framework_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssessmentFrameworkErrorBody]:
        """Deletes a custom framework in Audit Manager.

        Args:
            framework_id: The identifier for the custom framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}"),
            path_params=[param[str]("frameworkId", framework_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_framework_error_mapper,
            request_options=request_options,
        )

    async def get_assessment_framework(
        self, framework_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssessmentFrameworkResponse, GetAssessmentFrameworkErrorBody]:
        """Gets information about a specified framework.

        Args:
            framework_id: The identifier for the framework.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}"),
            path_params=[param[str]("frameworkId", framework_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssessmentFrameworkResponse],
            error_mapper=get_assessment_framework_error_mapper,
            request_options=request_options,
        )

    async def list_assessment_frameworks(
        self,
        framework_type: FrameworkTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentFrameworksResponse, ListAssessmentFrameworksErrorBody]:
        """Returns a list of the frameworks that are available in the Audit Manager framework library.

        Args:
            framework_type: The type of framework, such as a standard framework or a custom framework.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentFrameworks"),
            query_params=[
                param[FrameworkTypeOrStr]("frameworkType", framework_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssessmentFrameworksResponse],
            error_mapper=list_assessment_frameworks_error_mapper,
            request_options=request_options,
        )

    async def update_assessment_framework(
        self,
        framework_id: str,
        *,
        body: (
            AssessmentFrameworksRequestUpdateAssessmentFramework
            | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentFrameworkResponse, UpdateAssessmentFrameworkErrorBody]:
        """Updates a custom framework in Audit Manager.

        Args:
            framework_id: The unique identifier for the framework.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}"),
            path_params=[param[str]("frameworkId", framework_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentFrameworksRequestUpdateAssessmentFramework
                    | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssessmentFrameworkResponse],
            error_mapper=update_assessment_framework_error_mapper,
            request_options=request_options,
        )
