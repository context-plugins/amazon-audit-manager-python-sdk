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
from ..errors.associate_assessment_report_evidence_folder_error import (
    AssociateAssessmentReportEvidenceFolderErrorBody,
    associate_assessment_report_evidence_folder_error_mapper,
)
from ..errors.batch_associate_assessment_report_evidence_error import (
    BatchAssociateAssessmentReportEvidenceErrorBody,
    batch_associate_assessment_report_evidence_error_mapper,
)
from ..errors.batch_disassociate_assessment_report_evidence_error import (
    BatchDisassociateAssessmentReportEvidenceErrorBody,
    batch_disassociate_assessment_report_evidence_error_mapper,
)
from ..errors.disassociate_assessment_report_evidence_folder_error import (
    DisassociateAssessmentReportEvidenceFolderErrorBody,
    disassociate_assessment_report_evidence_folder_error_mapper,
)
from ..errors.get_assessment_report_url_error import (
    GetAssessmentReportUrlErrorBody,
    get_assessment_report_url_error_mapper,
)
from ..errors.get_change_logs_error import GetChangeLogsErrorBody, get_change_logs_error_mapper
from ..errors.get_evidence_file_upload_url_error import (
    GetEvidenceFileUploadUrlErrorBody,
    get_evidence_file_upload_url_error_mapper,
)
from ..errors.get_evidence_folder_error import GetEvidenceFolderErrorBody, get_evidence_folder_error_mapper
from ..errors.get_evidence_folders_by_assessment_control2_error import (
    GetEvidenceFoldersByAssessmentControl2ErrorBody,
    get_evidence_folders_by_assessment_control2_error_mapper,
)
from ..errors.get_evidence_folders_by_assessment_error import (
    GetEvidenceFoldersByAssessmentErrorBody,
    get_evidence_folders_by_assessment_error_mapper,
)
from ..errors.get_services_in_scope_error import GetServicesInScopeErrorBody, get_services_in_scope_error_mapper
from ..errors.list_keywords_for_data_source_error import (
    ListKeywordsForDataSourceErrorBody,
    list_keywords_for_data_source_error_mapper,
)
from ..errors.list_notifications_error import ListNotificationsErrorBody, list_notifications_error_mapper
from ..errors.start_assessment_framework_share_error import (
    StartAssessmentFrameworkShareErrorBody,
    start_assessment_framework_share_error_mapper,
)
from ..errors.update_assessment_control_set_status_error import (
    UpdateAssessmentControlSetStatusErrorBody,
    update_assessment_control_set_status_error_mapper,
)
from ..errors.validate_assessment_report_integrity_error import (
    ValidateAssessmentReportIntegrityErrorBody,
    validate_assessment_report_integrity_error_mapper,
)
from ..models.assessment_frameworks_share_requests_request import (
    AssessmentFrameworksShareRequestsRequest,
    AssessmentFrameworksShareRequestsRequestDict,
)
from ..models.assessment_reports_integrity_request import (
    AssessmentReportsIntegrityRequest,
    AssessmentReportsIntegrityRequestDict,
)
from ..models.assessments_associate_to_assessment_report_request import (
    AssessmentsAssociateToAssessmentReportRequest,
    AssessmentsAssociateToAssessmentReportRequestDict,
)
from ..models.assessments_batch_associate_to_assessment_report_request import (
    AssessmentsBatchAssociateToAssessmentReportRequest,
    AssessmentsBatchAssociateToAssessmentReportRequestDict,
)
from ..models.assessments_batch_disassociate_from_assessment_report_request import (
    AssessmentsBatchDisassociateFromAssessmentReportRequest,
    AssessmentsBatchDisassociateFromAssessmentReportRequestDict,
)
from ..models.assessments_control_sets_status_request import (
    AssessmentsControlSetsStatusRequest,
    AssessmentsControlSetsStatusRequestDict,
)
from ..models.assessments_disassociate_from_assessment_report_request import (
    AssessmentsDisassociateFromAssessmentReportRequest,
    AssessmentsDisassociateFromAssessmentReportRequestDict,
)
from ..models.batch_associate_assessment_report_evidence_response import BatchAssociateAssessmentReportEvidenceResponse
from ..models.batch_disassociate_assessment_report_evidence_response import (
    BatchDisassociateAssessmentReportEvidenceResponse,
)
from ..models.enums.source import SourceOrStr
from ..models.get_assessment_report_url_response import GetAssessmentReportUrlResponse
from ..models.get_change_logs_response import GetChangeLogsResponse
from ..models.get_evidence_file_upload_url_response import GetEvidenceFileUploadUrlResponse
from ..models.get_evidence_folder_response import GetEvidenceFolderResponse
from ..models.get_evidence_folders_by_assessment_control_response import GetEvidenceFoldersByAssessmentControlResponse
from ..models.get_evidence_folders_by_assessment_response import GetEvidenceFoldersByAssessmentResponse
from ..models.get_services_in_scope_response import GetServicesInScopeResponse
from ..models.list_keywords_for_data_source_response import ListKeywordsForDataSourceResponse
from ..models.list_notifications_response import ListNotificationsResponse
from ..models.start_assessment_framework_share_response import StartAssessmentFrameworkShareResponse
from ..models.update_assessment_control_set_status_response import UpdateAssessmentControlSetStatusResponse
from ..models.validate_assessment_report_integrity_response import ValidateAssessmentReportIntegrityResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates an evidence folder to an assessment report in an Audit Manager assessment.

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
            self._with_raw_response.associate_assessment_report_evidence_folder(
                assessment_id, body=body, request_options=request_options
            ),
        )

    def batch_associate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchAssociateToAssessmentReportRequest
            | AssessmentsBatchAssociateToAssessmentReportRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchAssociateAssessmentReportEvidenceResponse:
        """Associates a list of evidence to an assessment report in an Audit Manager assessment.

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
            self._with_raw_response.batch_associate_assessment_report_evidence(
                assessment_id, body=body, request_options=request_options
            ),
        )

    def batch_disassociate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchDisassociateFromAssessmentReportRequest
            | AssessmentsBatchDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDisassociateAssessmentReportEvidenceResponse:
        """Disassociates a list of evidence from an assessment report in Audit Manager.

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
            self._with_raw_response.batch_disassociate_assessment_report_evidence(
                assessment_id, body=body, request_options=request_options
            ),
        )

    def disassociate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDisassociateFromAssessmentReportRequest
            | AssessmentsDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates an evidence folder from the specified assessment report in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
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
            self._with_raw_response.disassociate_assessment_report_evidence_folder(
                assessment_id, body=body, request_options=request_options
            ),
        )

    def get_assessment_report_url(
        self, assessment_report_id: str, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAssessmentReportUrlResponse:
        """Gets the URL of an assessment report in Audit Manager.

        Args:
            assessment_report_id: The unique identifier for the assessment report.
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_assessment_report_url(
                assessment_report_id, assessment_id, request_options=request_options
            ),
        )

    def get_change_logs(
        self,
        assessment_id: str,
        *,
        control_set_id: str | None = None,
        control_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetChangeLogsResponse:
        """Gets a list of changelogs from Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_change_logs(
                assessment_id,
                control_set_id=control_set_id,
                control_id=control_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def get_evidence_file_upload_url(
        self, file_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEvidenceFileUploadUrlResponse:
        """Creates a presigned Amazon S3 URL that can be used to upload a file as manual evidence. For instructions on
        how to use this operation, see Upload a file from your browser in the Audit Manager User Guide. The following
        restrictions apply to this operation: Maximum size of an individual evidence file: 100 MB Number of daily manual
        evidence uploads per control: 100 Supported file formats: See Supported file types for manual evidence in the
        Audit Manager User Guide For more information about Audit Manager service restrictions, see Quotas and
        restrictions for Audit Manager.

        Args:
            file_name: The file that you want to upload. For a list of supported file formats, see Supported file types
                for manual evidence in the Audit Manager User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_evidence_file_upload_url(file_name, request_options=request_options))

    def get_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEvidenceFolderResponse:
        """Gets an evidence folder from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_evidence_folder(
                assessment_id, control_set_id, evidence_folder_id, request_options=request_options
            ),
        )

    def get_evidence_folders_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEvidenceFoldersByAssessmentResponse:
        """Gets the evidence folders from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_evidence_folders_by_assessment(
                assessment_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def get_evidence_folders_by_assessment_control2(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEvidenceFoldersByAssessmentControlResponse:
        """Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_evidence_folders_by_assessment_control2(
                assessment_id,
                control_set_id,
                control_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def get_services_in_scope(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetServicesInScopeResponse:
        """Gets a list of the Amazon Web Services services from which Audit Manager can collect evidence. Audit Manager
        defines which Amazon Web Services services are in scope for an assessment. Audit Manager infers this scope by
        examining the assessment’s controls and their data sources, and then mapping this information to one or more of
        the corresponding Amazon Web Services services that are in this list. For information about why it's no longer
        possible to specify services in scope manually, see I can't edit the services in scope for my assessment in the
        Troubleshooting section of the Audit Manager user guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_services_in_scope(request_options=request_options))

    def list_keywords_for_data_source(
        self,
        source: SourceOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListKeywordsForDataSourceResponse:
        """Returns a list of keywords that are pre-mapped to the specified control data source.

        Args:
            source: The control mapping data source that the keywords apply to.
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
            self._with_raw_response.list_keywords_for_data_source(
                source, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_notifications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNotificationsResponse:
        """Returns a list of all Audit Manager notifications.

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
            self._with_raw_response.list_notifications(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_assessment_framework_share(
        self,
        framework_id: str,
        *,
        body: AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAssessmentFrameworkShareResponse:
        """Creates a share request for a custom framework in Audit Manager. The share request specifies a recipient and
        notifies them that a custom framework is available. Recipients have 120 days to accept or decline the request.
        If no action is taken, the share request expires. When you create a share request, Audit Manager stores a
        snapshot of your custom framework in the US East (N. Virginia) Amazon Web Services Region. Audit Manager also
        stores a backup of the same snapshot in the US West (Oregon) Amazon Web Services Region. Audit Manager deletes
        the snapshot and the backup snapshot when one of the following events occurs: The sender revokes the share
        request. The recipient declines the share request. The recipient encounters an error and doesn't successfully
        accept the share request. The share request expires before the recipient responds to the request. When a sender
        resends a share request, the snapshot is replaced with an updated version that corresponds with the latest
        version of the custom framework. When a recipient accepts a share request, the snapshot is replicated into their
        Amazon Web Services account under the Amazon Web Services Region that was specified in the share request

        Args:
            framework_id: The unique identifier for the custom framework to be shared.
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
            self._with_raw_response.start_assessment_framework_share(
                framework_id, body=body, request_options=request_options
            ),
        )

    def update_assessment_control_set_status(
        self,
        assessment_id: str,
        control_set_id: str,
        *,
        body: AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentControlSetStatusResponse:
        """Updates the status of a control set in an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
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
            self._with_raw_response.update_assessment_control_set_status(
                assessment_id, control_set_id, body=body, request_options=request_options
            ),
        )

    def validate_assessment_report_integrity(
        self,
        *,
        body: AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ValidateAssessmentReportIntegrityResponse:
        """Validates the integrity of an assessment report in Audit Manager.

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
            self._with_raw_response.validate_assessment_report_integrity(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates an evidence folder to an assessment report in an Audit Manager assessment.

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
            await self._with_raw_response.associate_assessment_report_evidence_folder(
                assessment_id, body=body, request_options=request_options
            ),
        )

    async def batch_associate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchAssociateToAssessmentReportRequest
            | AssessmentsBatchAssociateToAssessmentReportRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchAssociateAssessmentReportEvidenceResponse:
        """Associates a list of evidence to an assessment report in an Audit Manager assessment.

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
            await self._with_raw_response.batch_associate_assessment_report_evidence(
                assessment_id, body=body, request_options=request_options
            ),
        )

    async def batch_disassociate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchDisassociateFromAssessmentReportRequest
            | AssessmentsBatchDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDisassociateAssessmentReportEvidenceResponse:
        """Disassociates a list of evidence from an assessment report in Audit Manager.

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
            await self._with_raw_response.batch_disassociate_assessment_report_evidence(
                assessment_id, body=body, request_options=request_options
            ),
        )

    async def disassociate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDisassociateFromAssessmentReportRequest
            | AssessmentsDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates an evidence folder from the specified assessment report in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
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
            await self._with_raw_response.disassociate_assessment_report_evidence_folder(
                assessment_id, body=body, request_options=request_options
            ),
        )

    async def get_assessment_report_url(
        self, assessment_report_id: str, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAssessmentReportUrlResponse:
        """Gets the URL of an assessment report in Audit Manager.

        Args:
            assessment_report_id: The unique identifier for the assessment report.
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_assessment_report_url(
                assessment_report_id, assessment_id, request_options=request_options
            ),
        )

    async def get_change_logs(
        self,
        assessment_id: str,
        *,
        control_set_id: str | None = None,
        control_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetChangeLogsResponse:
        """Gets a list of changelogs from Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_change_logs(
                assessment_id,
                control_set_id=control_set_id,
                control_id=control_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def get_evidence_file_upload_url(
        self, file_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEvidenceFileUploadUrlResponse:
        """Creates a presigned Amazon S3 URL that can be used to upload a file as manual evidence. For instructions on
        how to use this operation, see Upload a file from your browser in the Audit Manager User Guide. The following
        restrictions apply to this operation: Maximum size of an individual evidence file: 100 MB Number of daily manual
        evidence uploads per control: 100 Supported file formats: See Supported file types for manual evidence in the
        Audit Manager User Guide For more information about Audit Manager service restrictions, see Quotas and
        restrictions for Audit Manager.

        Args:
            file_name: The file that you want to upload. For a list of supported file formats, see Supported file types
                for manual evidence in the Audit Manager User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_evidence_file_upload_url(file_name, request_options=request_options)
        )

    async def get_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEvidenceFolderResponse:
        """Gets an evidence folder from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_evidence_folder(
                assessment_id, control_set_id, evidence_folder_id, request_options=request_options
            ),
        )

    async def get_evidence_folders_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEvidenceFoldersByAssessmentResponse:
        """Gets the evidence folders from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_evidence_folders_by_assessment(
                assessment_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def get_evidence_folders_by_assessment_control2(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEvidenceFoldersByAssessmentControlResponse:
        """Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_evidence_folders_by_assessment_control2(
                assessment_id,
                control_set_id,
                control_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def get_services_in_scope(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetServicesInScopeResponse:
        """Gets a list of the Amazon Web Services services from which Audit Manager can collect evidence. Audit Manager
        defines which Amazon Web Services services are in scope for an assessment. Audit Manager infers this scope by
        examining the assessment’s controls and their data sources, and then mapping this information to one or more of
        the corresponding Amazon Web Services services that are in this list. For information about why it's no longer
        possible to specify services in scope manually, see I can't edit the services in scope for my assessment in the
        Troubleshooting section of the Audit Manager user guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_services_in_scope(request_options=request_options))

    async def list_keywords_for_data_source(
        self,
        source: SourceOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListKeywordsForDataSourceResponse:
        """Returns a list of keywords that are pre-mapped to the specified control data source.

        Args:
            source: The control mapping data source that the keywords apply to.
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
            await self._with_raw_response.list_keywords_for_data_source(
                source, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_notifications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNotificationsResponse:
        """Returns a list of all Audit Manager notifications.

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
            await self._with_raw_response.list_notifications(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_assessment_framework_share(
        self,
        framework_id: str,
        *,
        body: AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAssessmentFrameworkShareResponse:
        """Creates a share request for a custom framework in Audit Manager. The share request specifies a recipient and
        notifies them that a custom framework is available. Recipients have 120 days to accept or decline the request.
        If no action is taken, the share request expires. When you create a share request, Audit Manager stores a
        snapshot of your custom framework in the US East (N. Virginia) Amazon Web Services Region. Audit Manager also
        stores a backup of the same snapshot in the US West (Oregon) Amazon Web Services Region. Audit Manager deletes
        the snapshot and the backup snapshot when one of the following events occurs: The sender revokes the share
        request. The recipient declines the share request. The recipient encounters an error and doesn't successfully
        accept the share request. The share request expires before the recipient responds to the request. When a sender
        resends a share request, the snapshot is replaced with an updated version that corresponds with the latest
        version of the custom framework. When a recipient accepts a share request, the snapshot is replicated into their
        Amazon Web Services account under the Amazon Web Services Region that was specified in the share request

        Args:
            framework_id: The unique identifier for the custom framework to be shared.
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
            await self._with_raw_response.start_assessment_framework_share(
                framework_id, body=body, request_options=request_options
            ),
        )

    async def update_assessment_control_set_status(
        self,
        assessment_id: str,
        control_set_id: str,
        *,
        body: AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentControlSetStatusResponse:
        """Updates the status of a control set in an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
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
            await self._with_raw_response.update_assessment_control_set_status(
                assessment_id, control_set_id, body=body, request_options=request_options
            ),
        )

    async def validate_assessment_report_integrity(
        self,
        *,
        body: AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ValidateAssessmentReportIntegrityResponse:
        """Validates the integrity of an assessment report in Audit Manager.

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
            await self._with_raw_response.validate_assessment_report_integrity(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateAssessmentReportEvidenceFolderErrorBody]:
        """Associates an evidence folder to an assessment report in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/associateToAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_assessment_report_evidence_folder_error_mapper,
            request_options=request_options,
        )

    def batch_associate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchAssociateToAssessmentReportRequest
            | AssessmentsBatchAssociateToAssessmentReportRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateAssessmentReportEvidenceResponse, BatchAssociateAssessmentReportEvidenceErrorBody]:
        """Associates a list of evidence to an assessment report in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/batchAssociateToAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsBatchAssociateToAssessmentReportRequest
                    | AssessmentsBatchAssociateToAssessmentReportRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchAssociateAssessmentReportEvidenceResponse],
            error_mapper=batch_associate_assessment_report_evidence_error_mapper,
            request_options=request_options,
        )

    def batch_disassociate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchDisassociateFromAssessmentReportRequest
            | AssessmentsBatchDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateAssessmentReportEvidenceResponse, BatchDisassociateAssessmentReportEvidenceErrorBody
    ]:
        """Disassociates a list of evidence from an assessment report in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/batchDisassociateFromAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsBatchDisassociateFromAssessmentReportRequest
                    | AssessmentsBatchDisassociateFromAssessmentReportRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDisassociateAssessmentReportEvidenceResponse],
            error_mapper=batch_disassociate_assessment_report_evidence_error_mapper,
            request_options=request_options,
        )

    def disassociate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDisassociateFromAssessmentReportRequest
            | AssessmentsDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAssessmentReportEvidenceFolderErrorBody]:
        """Disassociates an evidence folder from the specified assessment report in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/disassociateFromAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsDisassociateFromAssessmentReportRequest
                    | AssessmentsDisassociateFromAssessmentReportRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_assessment_report_evidence_folder_error_mapper,
            request_options=request_options,
        )

    def get_assessment_report_url(
        self, assessment_report_id: str, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssessmentReportUrlResponse, GetAssessmentReportUrlErrorBody]:
        """Gets the URL of an assessment report in Audit Manager.

        Args:
            assessment_report_id: The unique identifier for the assessment report.
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}/reports/{assessmentReportId}/url"),
            path_params=[
                param[str]("assessmentReportId", assessment_report_id),
                param[str]("assessmentId", assessment_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssessmentReportUrlResponse],
            error_mapper=get_assessment_report_url_error_mapper,
            request_options=request_options,
        )

    def get_change_logs(
        self,
        assessment_id: str,
        *,
        control_set_id: str | None = None,
        control_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetChangeLogsResponse, GetChangeLogsErrorBody]:
        """Gets a list of changelogs from Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}/changelogs"),
            path_params=[param[str]("assessmentId", assessment_id)],
            query_params=[
                param[str | None]("controlSetId", control_set_id),
                param[str | None]("controlId", control_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetChangeLogsResponse],
            error_mapper=get_change_logs_error_mapper,
            request_options=request_options,
        )

    def get_evidence_file_upload_url(
        self, file_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEvidenceFileUploadUrlResponse, GetEvidenceFileUploadUrlErrorBody]:
        """Creates a presigned Amazon S3 URL that can be used to upload a file as manual evidence. For instructions on
        how to use this operation, see Upload a file from your browser in the Audit Manager User Guide. The following
        restrictions apply to this operation: Maximum size of an individual evidence file: 100 MB Number of daily manual
        evidence uploads per control: 100 Supported file formats: See Supported file types for manual evidence in the
        Audit Manager User Guide For more information about Audit Manager service restrictions, see Quotas and
        restrictions for Audit Manager.

        Args:
            file_name: The file that you want to upload. For a list of supported file formats, see Supported file types
                for manual evidence in the Audit Manager User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evidenceFileUploadUrl"),
            query_params=[param[str]("fileName", file_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvidenceFileUploadUrlResponse],
            error_mapper=get_evidence_file_upload_url_error_mapper,
            request_options=request_options,
        )

    def get_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFolderResponse, GetEvidenceFolderErrorBody]:
        """Gets an evidence folder from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("evidenceFolderId", evidence_folder_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvidenceFolderResponse],
            error_mapper=get_evidence_folder_error_mapper,
            request_options=request_options,
        )

    def get_evidence_folders_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFoldersByAssessmentResponse, GetEvidenceFoldersByAssessmentErrorBody]:
        """Gets the evidence folders from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}/evidenceFolders"),
            path_params=[param[str]("assessmentId", assessment_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvidenceFoldersByAssessmentResponse],
            error_mapper=get_evidence_folders_by_assessment_error_mapper,
            request_options=request_options,
        )

    def get_evidence_folders_by_assessment_control2(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFoldersByAssessmentControlResponse, GetEvidenceFoldersByAssessmentControl2ErrorBody]:
        """Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/evidenceFolders-by-assessment-control/{controlSetId}/{controlId}"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("controlId", control_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvidenceFoldersByAssessmentControlResponse],
            error_mapper=get_evidence_folders_by_assessment_control2_error_mapper,
            request_options=request_options,
        )

    def get_services_in_scope(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetServicesInScopeResponse, GetServicesInScopeErrorBody]:
        """Gets a list of the Amazon Web Services services from which Audit Manager can collect evidence. Audit Manager
        defines which Amazon Web Services services are in scope for an assessment. Audit Manager infers this scope by
        examining the assessment’s controls and their data sources, and then mapping this information to one or more of
        the corresponding Amazon Web Services services that are in this list. For information about why it's no longer
        possible to specify services in scope manually, see I can't edit the services in scope for my assessment in the
        Troubleshooting section of the Audit Manager user guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/services"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetServicesInScopeResponse],
            error_mapper=get_services_in_scope_error_mapper,
            request_options=request_options,
        )

    def list_keywords_for_data_source(
        self,
        source: SourceOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKeywordsForDataSourceResponse, ListKeywordsForDataSourceErrorBody]:
        """Returns a list of keywords that are pre-mapped to the specified control data source.

        Args:
            source: The control mapping data source that the keywords apply to.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dataSourceKeywords"),
            query_params=[
                param[SourceOrStr]("source", source),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListKeywordsForDataSourceResponse],
            error_mapper=list_keywords_for_data_source_error_mapper,
            request_options=request_options,
        )

    def list_notifications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotificationsResponse, ListNotificationsErrorBody]:
        """Returns a list of all Audit Manager notifications.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notifications"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNotificationsResponse],
            error_mapper=list_notifications_error_mapper,
            request_options=request_options,
        )

    def start_assessment_framework_share(
        self,
        framework_id: str,
        *,
        body: AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAssessmentFrameworkShareResponse, StartAssessmentFrameworkShareErrorBody]:
        """Creates a share request for a custom framework in Audit Manager. The share request specifies a recipient and
        notifies them that a custom framework is available. Recipients have 120 days to accept or decline the request.
        If no action is taken, the share request expires. When you create a share request, Audit Manager stores a
        snapshot of your custom framework in the US East (N. Virginia) Amazon Web Services Region. Audit Manager also
        stores a backup of the same snapshot in the US West (Oregon) Amazon Web Services Region. Audit Manager deletes
        the snapshot and the backup snapshot when one of the following events occurs: The sender revokes the share
        request. The recipient declines the share request. The recipient encounters an error and doesn't successfully
        accept the share request. The share request expires before the recipient responds to the request. When a sender
        resends a share request, the snapshot is replaced with an updated version that corresponds with the latest
        version of the custom framework. When a recipient accepts a share request, the snapshot is replicated into their
        Amazon Web Services account under the Amazon Web Services Region that was specified in the share request

        Args:
            framework_id: The unique identifier for the custom framework to be shared.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}/shareRequests"),
            path_params=[param[str]("frameworkId", framework_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAssessmentFrameworkShareResponse],
            error_mapper=start_assessment_framework_share_error_mapper,
            request_options=request_options,
        )

    def update_assessment_control_set_status(
        self,
        assessment_id: str,
        control_set_id: str,
        *,
        body: AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentControlSetStatusResponse, UpdateAssessmentControlSetStatusErrorBody]:
        """Updates the status of a control set in an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/controlSets/{controlSetId}/status"),
            path_params=[param[str]("assessmentId", assessment_id), param[str]("controlSetId", control_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssessmentControlSetStatusResponse],
            error_mapper=update_assessment_control_set_status_error_mapper,
            request_options=request_options,
        )

    def validate_assessment_report_integrity(
        self,
        *,
        body: AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidateAssessmentReportIntegrityResponse, ValidateAssessmentReportIntegrityErrorBody]:
        """Validates the integrity of an assessment report in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessmentReports/integrity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ValidateAssessmentReportIntegrityResponse],
            error_mapper=validate_assessment_report_integrity_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateAssessmentReportEvidenceFolderErrorBody]:
        """Associates an evidence folder to an assessment report in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/associateToAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_assessment_report_evidence_folder_error_mapper,
            request_options=request_options,
        )

    async def batch_associate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchAssociateToAssessmentReportRequest
            | AssessmentsBatchAssociateToAssessmentReportRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateAssessmentReportEvidenceResponse, BatchAssociateAssessmentReportEvidenceErrorBody]:
        """Associates a list of evidence to an assessment report in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/batchAssociateToAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsBatchAssociateToAssessmentReportRequest
                    | AssessmentsBatchAssociateToAssessmentReportRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchAssociateAssessmentReportEvidenceResponse],
            error_mapper=batch_associate_assessment_report_evidence_error_mapper,
            request_options=request_options,
        )

    async def batch_disassociate_assessment_report_evidence(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsBatchDisassociateFromAssessmentReportRequest
            | AssessmentsBatchDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateAssessmentReportEvidenceResponse, BatchDisassociateAssessmentReportEvidenceErrorBody
    ]:
        """Disassociates a list of evidence from an assessment report in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/batchDisassociateFromAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsBatchDisassociateFromAssessmentReportRequest
                    | AssessmentsBatchDisassociateFromAssessmentReportRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDisassociateAssessmentReportEvidenceResponse],
            error_mapper=batch_disassociate_assessment_report_evidence_error_mapper,
            request_options=request_options,
        )

    async def disassociate_assessment_report_evidence_folder(
        self,
        assessment_id: str,
        *,
        body: (
            AssessmentsDisassociateFromAssessmentReportRequest
            | AssessmentsDisassociateFromAssessmentReportRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAssessmentReportEvidenceFolderErrorBody]:
        """Disassociates an evidence folder from the specified assessment report in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/disassociateFromAssessmentReport"),
            path_params=[param[str]("assessmentId", assessment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsDisassociateFromAssessmentReportRequest
                    | AssessmentsDisassociateFromAssessmentReportRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_assessment_report_evidence_folder_error_mapper,
            request_options=request_options,
        )

    async def get_assessment_report_url(
        self, assessment_report_id: str, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssessmentReportUrlResponse, GetAssessmentReportUrlErrorBody]:
        """Gets the URL of an assessment report in Audit Manager.

        Args:
            assessment_report_id: The unique identifier for the assessment report.
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}/reports/{assessmentReportId}/url"),
            path_params=[
                param[str]("assessmentReportId", assessment_report_id),
                param[str]("assessmentId", assessment_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssessmentReportUrlResponse],
            error_mapper=get_assessment_report_url_error_mapper,
            request_options=request_options,
        )

    async def get_change_logs(
        self,
        assessment_id: str,
        *,
        control_set_id: str | None = None,
        control_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetChangeLogsResponse, GetChangeLogsErrorBody]:
        """Gets a list of changelogs from Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}/changelogs"),
            path_params=[param[str]("assessmentId", assessment_id)],
            query_params=[
                param[str | None]("controlSetId", control_set_id),
                param[str | None]("controlId", control_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetChangeLogsResponse],
            error_mapper=get_change_logs_error_mapper,
            request_options=request_options,
        )

    async def get_evidence_file_upload_url(
        self, file_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEvidenceFileUploadUrlResponse, GetEvidenceFileUploadUrlErrorBody]:
        """Creates a presigned Amazon S3 URL that can be used to upload a file as manual evidence. For instructions on
        how to use this operation, see Upload a file from your browser in the Audit Manager User Guide. The following
        restrictions apply to this operation: Maximum size of an individual evidence file: 100 MB Number of daily manual
        evidence uploads per control: 100 Supported file formats: See Supported file types for manual evidence in the
        Audit Manager User Guide For more information about Audit Manager service restrictions, see Quotas and
        restrictions for Audit Manager.

        Args:
            file_name: The file that you want to upload. For a list of supported file formats, see Supported file types
                for manual evidence in the Audit Manager User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evidenceFileUploadUrl"),
            query_params=[param[str]("fileName", file_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvidenceFileUploadUrlResponse],
            error_mapper=get_evidence_file_upload_url_error_mapper,
            request_options=request_options,
        )

    async def get_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFolderResponse, GetEvidenceFolderErrorBody]:
        """Gets an evidence folder from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("evidenceFolderId", evidence_folder_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvidenceFolderResponse],
            error_mapper=get_evidence_folder_error_mapper,
            request_options=request_options,
        )

    async def get_evidence_folders_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFoldersByAssessmentResponse, GetEvidenceFoldersByAssessmentErrorBody]:
        """Gets the evidence folders from a specified assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/assessments/{assessmentId}/evidenceFolders"),
            path_params=[param[str]("assessmentId", assessment_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvidenceFoldersByAssessmentResponse],
            error_mapper=get_evidence_folders_by_assessment_error_mapper,
            request_options=request_options,
        )

    async def get_evidence_folders_by_assessment_control2(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFoldersByAssessmentControlResponse, GetEvidenceFoldersByAssessmentControl2ErrorBody]:
        """Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/evidenceFolders-by-assessment-control/{controlSetId}/{controlId}"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("controlId", control_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvidenceFoldersByAssessmentControlResponse],
            error_mapper=get_evidence_folders_by_assessment_control2_error_mapper,
            request_options=request_options,
        )

    async def get_services_in_scope(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetServicesInScopeResponse, GetServicesInScopeErrorBody]:
        """Gets a list of the Amazon Web Services services from which Audit Manager can collect evidence. Audit Manager
        defines which Amazon Web Services services are in scope for an assessment. Audit Manager infers this scope by
        examining the assessment’s controls and their data sources, and then mapping this information to one or more of
        the corresponding Amazon Web Services services that are in this list. For information about why it's no longer
        possible to specify services in scope manually, see I can't edit the services in scope for my assessment in the
        Troubleshooting section of the Audit Manager user guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/services"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetServicesInScopeResponse],
            error_mapper=get_services_in_scope_error_mapper,
            request_options=request_options,
        )

    async def list_keywords_for_data_source(
        self,
        source: SourceOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKeywordsForDataSourceResponse, ListKeywordsForDataSourceErrorBody]:
        """Returns a list of keywords that are pre-mapped to the specified control data source.

        Args:
            source: The control mapping data source that the keywords apply to.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dataSourceKeywords"),
            query_params=[
                param[SourceOrStr]("source", source),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListKeywordsForDataSourceResponse],
            error_mapper=list_keywords_for_data_source_error_mapper,
            request_options=request_options,
        )

    async def list_notifications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotificationsResponse, ListNotificationsErrorBody]:
        """Returns a list of all Audit Manager notifications.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notifications"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNotificationsResponse],
            error_mapper=list_notifications_error_mapper,
            request_options=request_options,
        )

    async def start_assessment_framework_share(
        self,
        framework_id: str,
        *,
        body: AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAssessmentFrameworkShareResponse, StartAssessmentFrameworkShareErrorBody]:
        """Creates a share request for a custom framework in Audit Manager. The share request specifies a recipient and
        notifies them that a custom framework is available. Recipients have 120 days to accept or decline the request.
        If no action is taken, the share request expires. When you create a share request, Audit Manager stores a
        snapshot of your custom framework in the US East (N. Virginia) Amazon Web Services Region. Audit Manager also
        stores a backup of the same snapshot in the US West (Oregon) Amazon Web Services Region. Audit Manager deletes
        the snapshot and the backup snapshot when one of the following events occurs: The sender revokes the share
        request. The recipient declines the share request. The recipient encounters an error and doesn't successfully
        accept the share request. The share request expires before the recipient responds to the request. When a sender
        resends a share request, the snapshot is replaced with an updated version that corresponds with the latest
        version of the custom framework. When a recipient accepts a share request, the snapshot is replicated into their
        Amazon Web Services account under the Amazon Web Services Region that was specified in the share request

        Args:
            framework_id: The unique identifier for the custom framework to be shared.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessmentFrameworks/{frameworkId}/shareRequests"),
            path_params=[param[str]("frameworkId", framework_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAssessmentFrameworkShareResponse],
            error_mapper=start_assessment_framework_share_error_mapper,
            request_options=request_options,
        )

    async def update_assessment_control_set_status(
        self,
        assessment_id: str,
        control_set_id: str,
        *,
        body: AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentControlSetStatusResponse, UpdateAssessmentControlSetStatusErrorBody]:
        """Updates the status of a control set in an Audit Manager assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/assessments/{assessmentId}/controlSets/{controlSetId}/status"),
            path_params=[param[str]("assessmentId", assessment_id), param[str]("controlSetId", control_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssessmentControlSetStatusResponse],
            error_mapper=update_assessment_control_set_status_error_mapper,
            request_options=request_options,
        )

    async def validate_assessment_report_integrity(
        self,
        *,
        body: AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ValidateAssessmentReportIntegrityResponse, ValidateAssessmentReportIntegrityErrorBody]:
        """Validates the integrity of an assessment report in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/assessmentReports/integrity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ValidateAssessmentReportIntegrityResponse],
            error_mapper=validate_assessment_report_integrity_error_mapper,
            request_options=request_options,
        )
