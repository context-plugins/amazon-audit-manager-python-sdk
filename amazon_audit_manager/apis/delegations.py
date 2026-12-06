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
from ..errors.batch_create_delegation_by_assessment_error import (
    BatchCreateDelegationByAssessmentErrorBody,
    batch_create_delegation_by_assessment_error_mapper,
)
from ..errors.batch_delete_delegation_by_assessment_error import (
    BatchDeleteDelegationByAssessmentErrorBody,
    batch_delete_delegation_by_assessment_error_mapper,
)
from ..errors.get_delegations_error import GetDelegationsErrorBody, get_delegations_error_mapper
from ..models.assessments_delegations_request import AssessmentsDelegationsRequest, AssessmentsDelegationsRequestDict
from ..models.assessments_delegations_request_batch_delete_delegation_by_assessment import (
    AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment,
    AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict,
)
from ..models.batch_create_delegation_by_assessment_response import BatchCreateDelegationByAssessmentResponse
from ..models.batch_delete_delegation_by_assessment_response import BatchDeleteDelegationByAssessmentResponse
from ..models.get_delegations_response import GetDelegationsResponse
from ..server.server import Server


class Delegations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DelegationsWithRawResponse(client, server, auth)

    def batch_create_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchCreateDelegationByAssessmentResponse:
        """Creates a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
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
            self._with_raw_response.batch_create_delegation_by_assessment(
                assessment_id, body=body, request_options=request_options
            ),
        )

    def batch_delete_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment
            | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteDelegationByAssessmentResponse:
        """Deletes a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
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
            self._with_raw_response.batch_delete_delegation_by_assessment(
                assessment_id, body=body, request_options=request_options
            ),
        )

    def get_delegations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDelegationsResponse:
        """Gets a list of delegations from an audit owner to a delegate.

        Args:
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
            self._with_raw_response.get_delegations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DelegationsWithRawResponse:
        return self._with_raw_response


class AsyncDelegations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDelegationsWithRawResponse(client, server, auth)

    async def batch_create_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchCreateDelegationByAssessmentResponse:
        """Creates a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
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
            await self._with_raw_response.batch_create_delegation_by_assessment(
                assessment_id, body=body, request_options=request_options
            ),
        )

    async def batch_delete_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment
            | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteDelegationByAssessmentResponse:
        """Deletes a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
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
            await self._with_raw_response.batch_delete_delegation_by_assessment(
                assessment_id, body=body, request_options=request_options
            ),
        )

    async def get_delegations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDelegationsResponse:
        """Gets a list of delegations from an audit owner to a delegate.

        Args:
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
            await self._with_raw_response.get_delegations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDelegationsWithRawResponse:
        return self._with_raw_response


class DelegationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateDelegationByAssessmentResponse, BatchCreateDelegationByAssessmentErrorBody]:
        """Creates a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessments/{assessmentId}/delegations"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchCreateDelegationByAssessmentResponse],
            error_mapper=batch_create_delegation_by_assessment_error_mapper,
            request_options=request_options,
        )

    def batch_delete_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment
            | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteDelegationByAssessmentResponse, BatchDeleteDelegationByAssessmentErrorBody]:
        """Deletes a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/delegations"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment
                    | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteDelegationByAssessmentResponse],
            error_mapper=batch_delete_delegation_by_assessment_error_mapper,
            request_options=request_options,
        )

    def get_delegations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDelegationsResponse, GetDelegationsErrorBody]:
        """Gets a list of delegations from an audit owner to a delegate.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/delegations"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDelegationsResponse],
            error_mapper=get_delegations_error_mapper,
            request_options=request_options,
        )


class AsyncDelegationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_create_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateDelegationByAssessmentResponse, BatchCreateDelegationByAssessmentErrorBody]:
        """Creates a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessments/{assessmentId}/delegations"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchCreateDelegationByAssessmentResponse],
            error_mapper=batch_create_delegation_by_assessment_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_delegation_by_assessment(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment
            | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteDelegationByAssessmentResponse, BatchDeleteDelegationByAssessmentErrorBody]:
        """Deletes a batch of delegations for an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/delegations"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment
                    | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteDelegationByAssessmentResponse],
            error_mapper=batch_delete_delegation_by_assessment_error_mapper,
            request_options=request_options,
        )

    async def get_delegations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDelegationsResponse, GetDelegationsErrorBody]:
        """Gets a list of delegations from an audit owner to a delegate.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/delegations"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDelegationsResponse],
            error_mapper=get_delegations_error_mapper,
            request_options=request_options,
        )
