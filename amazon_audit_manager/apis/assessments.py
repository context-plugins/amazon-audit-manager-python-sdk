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
from ..errors.create_assessment_error import CreateAssessmentErrorBody, create_assessment_error_mapper
from ..errors.delete_assessment_error import DeleteAssessmentErrorBody, delete_assessment_error_mapper
from ..errors.get_assessment_error import GetAssessmentErrorBody, get_assessment_error_mapper
from ..errors.list_assessments_error import ListAssessmentsErrorBody, list_assessments_error_mapper
from ..errors.update_assessment_error import UpdateAssessmentErrorBody, update_assessment_error_mapper
from ..errors.update_assessment_status_error import (
    UpdateAssessmentStatusErrorBody,
    update_assessment_status_error_mapper,
)
from ..models.assessments_request import AssessmentsRequest, AssessmentsRequestDict
from ..models.assessments_request_update_assessment import (
    AssessmentsRequestUpdateAssessment,
    AssessmentsRequestUpdateAssessmentDict,
)
from ..models.assessments_status_request import AssessmentsStatusRequest, AssessmentsStatusRequestDict
from ..models.create_assessment_response import CreateAssessmentResponse
from ..models.enums.status_list_assessments import StatusListAssessmentsOrStr
from ..models.get_assessment_response import GetAssessmentResponse
from ..models.list_assessments_response import ListAssessmentsResponse
from ..models.update_assessment_response import UpdateAssessmentResponse
from ..models.update_assessment_status_response import UpdateAssessmentStatusResponse
from ..server.server import Server


class Assessments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssessmentsWithRawResponse(client, server, auth)

    def create_assessment(
        self,
        *,
        body: AssessmentsRequest | AssessmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAssessmentResponse:
        """Creates an assessment in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_assessment(body=body, request_options=request_options))

    def delete_assessment(
        self, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_assessment(assessment_id, request_options=request_options))

    def get_assessment(
        self, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAssessmentResponse:
        """Gets information about a specified assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_assessment(assessment_id, request_options=request_options))

    def list_assessments(
        self,
        *,
        status: StatusListAssessmentsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssessmentsResponse:
        """Returns a list of current and past assessments from Audit Manager.

        Args:
            status: The current status of the assessment.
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
            self._with_raw_response.list_assessments(
                status=status, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentResponse:
        """Edits an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_assessment(assessment_id, body=body, request_options=request_options)
        )

    def update_assessment_status(
        self,
        assessment_id: str,
        *,
        body: AssessmentsStatusRequest | AssessmentsStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentStatusResponse:
        """Updates the status of an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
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
            self._with_raw_response.update_assessment_status(assessment_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AssessmentsWithRawResponse:
        return self._with_raw_response


class AsyncAssessments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssessmentsWithRawResponse(client, server, auth)

    async def create_assessment(
        self,
        *,
        body: AssessmentsRequest | AssessmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAssessmentResponse:
        """Creates an assessment in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_assessment(body=body, request_options=request_options))

    async def delete_assessment(
        self, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_assessment(assessment_id, request_options=request_options))

    async def get_assessment(
        self, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAssessmentResponse:
        """Gets information about a specified assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_assessment(assessment_id, request_options=request_options))

    async def list_assessments(
        self,
        *,
        status: StatusListAssessmentsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssessmentsResponse:
        """Returns a list of current and past assessments from Audit Manager.

        Args:
            status: The current status of the assessment.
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
            await self._with_raw_response.list_assessments(
                status=status, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentResponse:
        """Edits an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_assessment(assessment_id, body=body, request_options=request_options)
        )

    async def update_assessment_status(
        self,
        assessment_id: str,
        *,
        body: AssessmentsStatusRequest | AssessmentsStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentStatusResponse:
        """Updates the status of an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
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
            await self._with_raw_response.update_assessment_status(
                assessment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAssessmentsWithRawResponse:
        return self._with_raw_response


class AssessmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_assessment(
        self,
        *,
        body: AssessmentsRequest | AssessmentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssessmentResponse, CreateAssessmentErrorBody]:
        """Creates an assessment in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsRequest | AssessmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAssessmentResponse],
            error_mapper=create_assessment_error_mapper,
            request_options=request_options,
        )

    def delete_assessment(
        self, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssessmentErrorBody]:
        """Deletes an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_error_mapper,
            request_options=request_options,
        )

    def get_assessment(
        self, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssessmentResponse, GetAssessmentErrorBody]:
        """Gets information about a specified assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssessmentResponse],
            error_mapper=get_assessment_error_mapper,
            request_options=request_options,
        )

    def list_assessments(
        self,
        *,
        status: StatusListAssessmentsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentsResponse, ListAssessmentsErrorBody]:
        """Returns a list of current and past assessments from Audit Manager.

        Args:
            status: The current status of the assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments"),
            query_params=[
                param[StatusListAssessmentsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssessmentsResponse],
            error_mapper=list_assessments_error_mapper,
            request_options=request_options,
        )

    def update_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentResponse, UpdateAssessmentErrorBody]:
        """Edits an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssessmentResponse],
            error_mapper=update_assessment_error_mapper,
            request_options=request_options,
        )

    def update_assessment_status(
        self,
        assessment_id: str,
        *,
        body: AssessmentsStatusRequest | AssessmentsStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentStatusResponse, UpdateAssessmentStatusErrorBody]:
        """Updates the status of an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/status"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsStatusRequest | AssessmentsStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssessmentStatusResponse],
            error_mapper=update_assessment_status_error_mapper,
            request_options=request_options,
        )


class AsyncAssessmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_assessment(
        self,
        *,
        body: AssessmentsRequest | AssessmentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssessmentResponse, CreateAssessmentErrorBody]:
        """Creates an assessment in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsRequest | AssessmentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAssessmentResponse],
            error_mapper=create_assessment_error_mapper,
            request_options=request_options,
        )

    async def delete_assessment(
        self, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssessmentErrorBody]:
        """Deletes an assessment in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_error_mapper,
            request_options=request_options,
        )

    async def get_assessment(
        self, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssessmentResponse, GetAssessmentErrorBody]:
        """Gets information about a specified assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssessmentResponse],
            error_mapper=get_assessment_error_mapper,
            request_options=request_options,
        )

    async def list_assessments(
        self,
        *,
        status: StatusListAssessmentsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentsResponse, ListAssessmentsErrorBody]:
        """Returns a list of current and past assessments from Audit Manager.

        Args:
            status: The current status of the assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments"),
            query_params=[
                param[StatusListAssessmentsOrStr | None]("status", status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssessmentsResponse],
            error_mapper=list_assessments_error_mapper,
            request_options=request_options,
        )

    async def update_assessment(
        self,
        assessment_id: str,
        *,
        body: AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentResponse, UpdateAssessmentErrorBody]:
        """Edits an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssessmentResponse],
            error_mapper=update_assessment_error_mapper,
            request_options=request_options,
        )

    async def update_assessment_status(
        self,
        assessment_id: str,
        *,
        body: AssessmentsStatusRequest | AssessmentsStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentStatusResponse, UpdateAssessmentStatusErrorBody]:
        """Updates the status of an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/status"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsStatusRequest | AssessmentsStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssessmentStatusResponse],
            error_mapper=update_assessment_status_error_mapper,
            request_options=request_options,
        )
