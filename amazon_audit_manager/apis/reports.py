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
from ..errors.create_assessment_report_error import (
    CreateAssessmentReportErrorBody,
    create_assessment_report_error_mapper,
)
from ..errors.delete_assessment_report_error import (
    DeleteAssessmentReportErrorBody,
    delete_assessment_report_error_mapper,
)
from ..errors.list_assessment_reports_error import ListAssessmentReportsErrorBody, list_assessment_reports_error_mapper
from ..models.assessments_reports_request import AssessmentsReportsRequest, AssessmentsReportsRequestDict
from ..models.create_assessment_report_response import CreateAssessmentReportResponse
from ..models.list_assessment_reports_response import ListAssessmentReportsResponse
from ..server.server import Server


class Reports:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReportsWithRawResponse(client, server, auth)

    def create_assessment_report(
        self,
        assessment_id: str,
        *,
        body: AssessmentsReportsRequest | AssessmentsReportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAssessmentReportResponse:
        """Creates an assessment report for the specified assessment.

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
            self._with_raw_response.create_assessment_report(assessment_id, body=body, request_options=request_options)
        )

    def delete_assessment_report(
        self, assessment_id: str, assessment_report_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an assessment report in Audit Manager. When you run the DeleteAssessmentReport operation, Audit
        Manager attempts to delete the following data: The specified assessment report that’s stored in your S3 bucket
        The associated metadata that’s stored in Audit Manager If Audit Manager can’t access the assessment report in
        your S3 bucket, the report isn’t deleted. In this event, the DeleteAssessmentReport operation doesn’t fail.
        Instead, it proceeds to delete the associated metadata only. You must then delete the assessment report from the
        S3 bucket yourself. This scenario happens when Audit Manager receives a 403 (Forbidden) or 404 (Not Found) error
        from Amazon S3. To avoid this, make sure that your S3 bucket is available, and that you configured the correct
        permissions for Audit Manager to delete resources in your S3 bucket. For an example permissions policy that you
        can use, see Assessment report destination permissions in the Audit Manager User Guide. For information about
        the issues that could cause a 403 (Forbidden) or 404 (Not Found) error from Amazon S3, see List of Error Codes
        in the Amazon Simple Storage Service API Reference.

        Args:
            assessment_id: The unique identifier for the assessment.
            assessment_report_id: The unique identifier for the assessment report.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_assessment_report(
                assessment_id, assessment_report_id, request_options=request_options
            ),
        )

    def list_assessment_reports(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssessmentReportsResponse:
        """Returns a list of assessment reports created in Audit Manager.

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
            self._with_raw_response.list_assessment_reports(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ReportsWithRawResponse:
        return self._with_raw_response


class AsyncReports:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReportsWithRawResponse(client, server, auth)

    async def create_assessment_report(
        self,
        assessment_id: str,
        *,
        body: AssessmentsReportsRequest | AssessmentsReportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAssessmentReportResponse:
        """Creates an assessment report for the specified assessment.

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
            await self._with_raw_response.create_assessment_report(
                assessment_id, body=body, request_options=request_options
            ),
        )

    async def delete_assessment_report(
        self, assessment_id: str, assessment_report_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an assessment report in Audit Manager. When you run the DeleteAssessmentReport operation, Audit
        Manager attempts to delete the following data: The specified assessment report that’s stored in your S3 bucket
        The associated metadata that’s stored in Audit Manager If Audit Manager can’t access the assessment report in
        your S3 bucket, the report isn’t deleted. In this event, the DeleteAssessmentReport operation doesn’t fail.
        Instead, it proceeds to delete the associated metadata only. You must then delete the assessment report from the
        S3 bucket yourself. This scenario happens when Audit Manager receives a 403 (Forbidden) or 404 (Not Found) error
        from Amazon S3. To avoid this, make sure that your S3 bucket is available, and that you configured the correct
        permissions for Audit Manager to delete resources in your S3 bucket. For an example permissions policy that you
        can use, see Assessment report destination permissions in the Audit Manager User Guide. For information about
        the issues that could cause a 403 (Forbidden) or 404 (Not Found) error from Amazon S3, see List of Error Codes
        in the Amazon Simple Storage Service API Reference.

        Args:
            assessment_id: The unique identifier for the assessment.
            assessment_report_id: The unique identifier for the assessment report.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_assessment_report(
                assessment_id, assessment_report_id, request_options=request_options
            ),
        )

    async def list_assessment_reports(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssessmentReportsResponse:
        """Returns a list of assessment reports created in Audit Manager.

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
            await self._with_raw_response.list_assessment_reports(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReportsWithRawResponse:
        return self._with_raw_response


class ReportsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_assessment_report(
        self,
        assessment_id: str,
        *,
        body: AssessmentsReportsRequest | AssessmentsReportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssessmentReportResponse, CreateAssessmentReportErrorBody]:
        """Creates an assessment report for the specified assessment.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessments/{assessmentId}/reports"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsReportsRequest | AssessmentsReportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAssessmentReportResponse],
            error_mapper=create_assessment_report_error_mapper,
            request_options=request_options,
        )

    def delete_assessment_report(
        self, assessment_id: str, assessment_report_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssessmentReportErrorBody]:
        """Deletes an assessment report in Audit Manager. When you run the DeleteAssessmentReport operation, Audit
        Manager attempts to delete the following data: The specified assessment report that’s stored in your S3 bucket
        The associated metadata that’s stored in Audit Manager If Audit Manager can’t access the assessment report in
        your S3 bucket, the report isn’t deleted. In this event, the DeleteAssessmentReport operation doesn’t fail.
        Instead, it proceeds to delete the associated metadata only. You must then delete the assessment report from the
        S3 bucket yourself. This scenario happens when Audit Manager receives a 403 (Forbidden) or 404 (Not Found) error
        from Amazon S3. To avoid this, make sure that your S3 bucket is available, and that you configured the correct
        permissions for Audit Manager to delete resources in your S3 bucket. For an example permissions policy that you
        can use, see Assessment report destination permissions in the Audit Manager User Guide. For information about
        the issues that could cause a 403 (Forbidden) or 404 (Not Found) error from Amazon S3, see List of Error Codes
        in the Amazon Simple Storage Service API Reference.

        Args:
            assessment_id: The unique identifier for the assessment.
            assessment_report_id: The unique identifier for the assessment report.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessments/{assessmentId}/reports/{assessmentReportId}"),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("assessmentReportId", assessment_report_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_report_error_mapper,
            request_options=request_options,
        )

    def list_assessment_reports(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentReportsResponse, ListAssessmentReportsErrorBody]:
        """Returns a list of assessment reports created in Audit Manager.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentReports"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssessmentReportsResponse],
            error_mapper=list_assessment_reports_error_mapper,
            request_options=request_options,
        )


class AsyncReportsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_assessment_report(
        self,
        assessment_id: str,
        *,
        body: AssessmentsReportsRequest | AssessmentsReportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAssessmentReportResponse, CreateAssessmentReportErrorBody]:
        """Creates an assessment report for the specified assessment.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessments/{assessmentId}/reports"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsReportsRequest | AssessmentsReportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAssessmentReportResponse],
            error_mapper=create_assessment_report_error_mapper,
            request_options=request_options,
        )

    async def delete_assessment_report(
        self, assessment_id: str, assessment_report_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAssessmentReportErrorBody]:
        """Deletes an assessment report in Audit Manager. When you run the DeleteAssessmentReport operation, Audit
        Manager attempts to delete the following data: The specified assessment report that’s stored in your S3 bucket
        The associated metadata that’s stored in Audit Manager If Audit Manager can’t access the assessment report in
        your S3 bucket, the report isn’t deleted. In this event, the DeleteAssessmentReport operation doesn’t fail.
        Instead, it proceeds to delete the associated metadata only. You must then delete the assessment report from the
        S3 bucket yourself. This scenario happens when Audit Manager receives a 403 (Forbidden) or 404 (Not Found) error
        from Amazon S3. To avoid this, make sure that your S3 bucket is available, and that you configured the correct
        permissions for Audit Manager to delete resources in your S3 bucket. For an example permissions policy that you
        can use, see Assessment report destination permissions in the Audit Manager User Guide. For information about
        the issues that could cause a 403 (Forbidden) or 404 (Not Found) error from Amazon S3, see List of Error Codes
        in the Amazon Simple Storage Service API Reference.

        Args:
            assessment_id: The unique identifier for the assessment.
            assessment_report_id: The unique identifier for the assessment report.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/assessments/{assessmentId}/reports/{assessmentReportId}"),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("assessmentReportId", assessment_report_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_assessment_report_error_mapper,
            request_options=request_options,
        )

    async def list_assessment_reports(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssessmentReportsResponse, ListAssessmentReportsErrorBody]:
        """Returns a list of assessment reports created in Audit Manager.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessmentReports"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssessmentReportsResponse],
            error_mapper=list_assessment_reports_error_mapper,
            request_options=request_options,
        )
