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
from ..errors.delete_assessment_framework_share_error import (
    DeleteAssessmentFrameworkShareErrorBody,
    delete_assessment_framework_share_error_mapper,
)
from ..errors.list_assessment_framework_share_requests_error import (
    ListAssessmentFrameworkShareRequestsErrorBody,
    list_assessment_framework_share_requests_error_mapper,
)
from ..errors.update_assessment_framework_share_error import (
    UpdateAssessmentFrameworkShareErrorBody,
    update_assessment_framework_share_error_mapper,
)
from ..models.assessment_framework_share_requests_request import (
    AssessmentFrameworkShareRequestsRequest,
    AssessmentFrameworkShareRequestsRequestDict,
)
from ..models.enums.request_type import RequestTypeOrStr
from ..models.list_assessment_framework_share_requests_response import ListAssessmentFrameworkShareRequestsResponse
from ..models.update_assessment_framework_share_response import UpdateAssessmentFrameworkShareResponse
from ..server.server import Server


class Assessmentframeworksharerequests:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssessmentframeworksharerequestsWithRawResponse(client, server, auth)

    def delete_assessment_framework_share(
        self, request_id: str, request_type: RequestTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request to be deleted.
            request_type: Specifies whether the share request is a sent request or a received request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_assessment_framework_share(
                request_id, request_type, request_options=request_options
            ),
        )

    def list_assessment_framework_share_requests(
        self,
        request_type: RequestTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssessmentFrameworkShareRequestsResponse:
        """Returns a list of sent or received share requests for custom frameworks in Audit Manager.

        Args:
            request_type: Specifies whether the share request is a sent request or a received request.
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
            self._with_raw_response.list_assessment_framework_share_requests(
                request_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_assessment_framework_share(
        self,
        request_id: str,
        *,
        body: AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentFrameworkShareResponse:
        """Updates a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request.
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
            self._with_raw_response.update_assessment_framework_share(
                request_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AssessmentframeworksharerequestsWithRawResponse:
        return self._with_raw_response


class AsyncAssessmentframeworksharerequests:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssessmentframeworksharerequestsWithRawResponse(client, server, auth)

    async def delete_assessment_framework_share(
        self,
        request_id: str,
        request_type: RequestTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request to be deleted.
            request_type: Specifies whether the share request is a sent request or a received request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_assessment_framework_share(
                request_id, request_type, request_options=request_options
            ),
        )

    async def list_assessment_framework_share_requests(
        self,
        request_type: RequestTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssessmentFrameworkShareRequestsResponse:
        """Returns a list of sent or received share requests for custom frameworks in Audit Manager.

        Args:
            request_type: Specifies whether the share request is a sent request or a received request.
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
            await self._with_raw_response.list_assessment_framework_share_requests(
                request_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_assessment_framework_share(
        self,
        request_id: str,
        *,
        body: AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentFrameworkShareResponse:
        """Updates a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request.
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
            await self._with_raw_response.update_assessment_framework_share(
                request_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAssessmentframeworksharerequestsWithRawResponse:
        return self._with_raw_response


class AssessmentframeworksharerequestsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_assessment_framework_share(
        self, request_id: str, request_type: RequestTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssessmentFrameworkShareErrorBody]:
        """Deletes a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request to be deleted.
            request_type: Specifies whether the share request is a sent request or a received request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessmentFrameworkShareRequests/{requestId}"),
            path_params=[param[str]("requestId", request_id)],
            query_params=[param[RequestTypeOrStr]("requestType", request_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_framework_share_error_mapper,
            request_options=request_options,
        )

    def list_assessment_framework_share_requests(
        self,
        request_type: RequestTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentFrameworkShareRequestsResponse, ListAssessmentFrameworkShareRequestsErrorBody]:
        """Returns a list of sent or received share requests for custom frameworks in Audit Manager.

        Args:
            request_type: Specifies whether the share request is a sent request or a received request.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentFrameworkShareRequests"),
            query_params=[
                param[RequestTypeOrStr]("requestType", request_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssessmentFrameworkShareRequestsResponse],
            error_mapper=list_assessment_framework_share_requests_error_mapper,
            request_options=request_options,
        )

    def update_assessment_framework_share(
        self,
        request_id: str,
        *,
        body: AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentFrameworkShareResponse, UpdateAssessmentFrameworkShareErrorBody]:
        """Updates a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessmentFrameworkShareRequests/{requestId}"),
            path_params=[param[str]("requestId", request_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssessmentFrameworkShareResponse],
            error_mapper=update_assessment_framework_share_error_mapper,
            request_options=request_options,
        )


class AsyncAssessmentframeworksharerequestsWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def delete_assessment_framework_share(
        self,
        request_id: str,
        request_type: RequestTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAssessmentFrameworkShareErrorBody]:
        """Deletes a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request to be deleted.
            request_type: Specifies whether the share request is a sent request or a received request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessmentFrameworkShareRequests/{requestId}"),
            path_params=[param[str]("requestId", request_id)],
            query_params=[param[RequestTypeOrStr]("requestType", request_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_framework_share_error_mapper,
            request_options=request_options,
        )

    async def list_assessment_framework_share_requests(
        self,
        request_type: RequestTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentFrameworkShareRequestsResponse, ListAssessmentFrameworkShareRequestsErrorBody]:
        """Returns a list of sent or received share requests for custom frameworks in Audit Manager.

        Args:
            request_type: Specifies whether the share request is a sent request or a received request.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentFrameworkShareRequests"),
            query_params=[
                param[RequestTypeOrStr]("requestType", request_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssessmentFrameworkShareRequestsResponse],
            error_mapper=list_assessment_framework_share_requests_error_mapper,
            request_options=request_options,
        )

    async def update_assessment_framework_share(
        self,
        request_id: str,
        *,
        body: AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentFrameworkShareResponse, UpdateAssessmentFrameworkShareErrorBody]:
        """Updates a share request for a custom framework in Audit Manager.

        Args:
            request_id: The unique identifier for the share request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessmentFrameworkShareRequests/{requestId}"),
            path_params=[param[str]("requestId", request_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssessmentFrameworkShareResponse],
            error_mapper=update_assessment_framework_share_error_mapper,
            request_options=request_options,
        )
