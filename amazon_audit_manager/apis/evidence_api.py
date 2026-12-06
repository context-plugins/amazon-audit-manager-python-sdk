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
from ..errors.batch_import_evidence_to_assessment_control_error import (
    BatchImportEvidenceToAssessmentControlErrorBody,
    batch_import_evidence_to_assessment_control_error_mapper,
)
from ..errors.get_evidence_by_evidence_folder_error import (
    GetEvidenceByEvidenceFolderErrorBody,
    get_evidence_by_evidence_folder_error_mapper,
)
from ..errors.get_evidence_error import GetEvidenceErrorBody, get_evidence_error_mapper
from ..errors.get_evidence_folders_by_assessment_control_error import (
    GetEvidenceFoldersByAssessmentControlErrorBody,
    get_evidence_folders_by_assessment_control_error_mapper,
)
from ..models.assessments_control_sets_controls_control_id_evidence_request import (
    AssessmentsControlSetsControlsControlIdEvidenceRequest,
    AssessmentsControlSetsControlsControlIdEvidenceRequestDict,
)
from ..models.batch_import_evidence_to_assessment_control_response import BatchImportEvidenceToAssessmentControlResponse
from ..models.get_evidence_by_evidence_folder_response import GetEvidenceByEvidenceFolderResponse
from ..models.get_evidence_folders_by_assessment_control_response import GetEvidenceFoldersByAssessmentControlResponse
from ..models.get_evidence_response import GetEvidenceResponse
from ..server.server import Server


class EvidenceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EvidenceApiWithRawResponse(client, server, auth)

    def batch_import_evidence_to_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdEvidenceRequest
            | AssessmentsControlSetsControlsControlIdEvidenceRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchImportEvidenceToAssessmentControlResponse:
        """Adds one or more pieces of evidence to a control in an Audit Manager assessment. You can import manual
        evidence from any S3 bucket by specifying the S3 URI of the object. You can also upload a file from your
        browser, or enter plain text in response to a risk assessment question. The following restrictions apply to this
        action: manualEvidence can be only one of the following: evidenceFileName, s3ResourcePath, or textResponse
        Maximum size of an individual evidence file: 100 MB Number of daily manual evidence uploads per control: 100
        Supported file formats: See Supported file types for manual evidence in the Audit Manager User Guide For more
        information about Audit Manager service restrictions, see Quotas and restrictions for Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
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
            self._with_raw_response.batch_import_evidence_to_assessment_control(
                assessment_id, control_set_id, control_id, body=body, request_options=request_options
            ),
        )

    def get_evidence(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        evidence_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEvidenceResponse:
        """Gets information about a specified evidence item.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            evidence_id: The unique identifier for the evidence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_evidence(
                assessment_id, control_set_id, evidence_folder_id, evidence_id, request_options=request_options
            ),
        )

    def get_evidence_by_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEvidenceByEvidenceFolderResponse:
        """Gets all evidence from a specified evidence folder in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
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
            self._with_raw_response.get_evidence_by_evidence_folder(
                assessment_id,
                control_set_id,
                evidence_folder_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def get_evidence_folders_by_assessment_control(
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
            self._with_raw_response.get_evidence_folders_by_assessment_control(
                assessment_id,
                control_set_id,
                control_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> EvidenceApiWithRawResponse:
        return self._with_raw_response


class AsyncEvidenceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEvidenceApiWithRawResponse(client, server, auth)

    async def batch_import_evidence_to_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdEvidenceRequest
            | AssessmentsControlSetsControlsControlIdEvidenceRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchImportEvidenceToAssessmentControlResponse:
        """Adds one or more pieces of evidence to a control in an Audit Manager assessment. You can import manual
        evidence from any S3 bucket by specifying the S3 URI of the object. You can also upload a file from your
        browser, or enter plain text in response to a risk assessment question. The following restrictions apply to this
        action: manualEvidence can be only one of the following: evidenceFileName, s3ResourcePath, or textResponse
        Maximum size of an individual evidence file: 100 MB Number of daily manual evidence uploads per control: 100
        Supported file formats: See Supported file types for manual evidence in the Audit Manager User Guide For more
        information about Audit Manager service restrictions, see Quotas and restrictions for Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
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
            await self._with_raw_response.batch_import_evidence_to_assessment_control(
                assessment_id, control_set_id, control_id, body=body, request_options=request_options
            ),
        )

    async def get_evidence(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        evidence_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEvidenceResponse:
        """Gets information about a specified evidence item.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            evidence_id: The unique identifier for the evidence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_evidence(
                assessment_id, control_set_id, evidence_folder_id, evidence_id, request_options=request_options
            ),
        )

    async def get_evidence_by_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEvidenceByEvidenceFolderResponse:
        """Gets all evidence from a specified evidence folder in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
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
            await self._with_raw_response.get_evidence_by_evidence_folder(
                assessment_id,
                control_set_id,
                evidence_folder_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def get_evidence_folders_by_assessment_control(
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
            await self._with_raw_response.get_evidence_folders_by_assessment_control(
                assessment_id,
                control_set_id,
                control_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEvidenceApiWithRawResponse:
        return self._with_raw_response


class EvidenceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_import_evidence_to_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdEvidenceRequest
            | AssessmentsControlSetsControlsControlIdEvidenceRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchImportEvidenceToAssessmentControlResponse, BatchImportEvidenceToAssessmentControlErrorBody]:
        """Adds one or more pieces of evidence to a control in an Audit Manager assessment. You can import manual
        evidence from any S3 bucket by specifying the S3 URI of the object. You can also upload a file from your
        browser, or enter plain text in response to a risk assessment question. The following restrictions apply to this
        action: manualEvidence can be only one of the following: evidenceFileName, s3ResourcePath, or textResponse
        Maximum size of an individual evidence file: 100 MB Number of daily manual evidence uploads per control: 100
        Supported file formats: See Supported file types for manual evidence in the Audit Manager User Guide For more
        information about Audit Manager service restrictions, see Quotas and restrictions for Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}/evidence"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("controlId", control_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsControlSetsControlsControlIdEvidenceRequest
                    | AssessmentsControlSetsControlsControlIdEvidenceRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchImportEvidenceToAssessmentControlResponse],
            error_mapper=batch_import_evidence_to_assessment_control_error_mapper,
            request_options=request_options,
        )

    def get_evidence(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        evidence_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceResponse, GetEvidenceErrorBody]:
        """Gets information about a specified evidence item.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            evidence_id: The unique identifier for the evidence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence/{evidenceId}",
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("evidenceFolderId", evidence_folder_id),
                param[str]("evidenceId", evidence_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvidenceResponse],
            error_mapper=get_evidence_error_mapper,
            request_options=request_options,
        )

    def get_evidence_by_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceByEvidenceFolderResponse, GetEvidenceByEvidenceFolderErrorBody]:
        """Gets all evidence from a specified evidence folder in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("evidenceFolderId", evidence_folder_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEvidenceByEvidenceFolderResponse],
            error_mapper=get_evidence_by_evidence_folder_error_mapper,
            request_options=request_options,
        )

    def get_evidence_folders_by_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFoldersByAssessmentControlResponse, GetEvidenceFoldersByAssessmentControlErrorBody]:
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
            error_mapper=get_evidence_folders_by_assessment_control_error_mapper,
            request_options=request_options,
        )


class AsyncEvidenceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_import_evidence_to_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdEvidenceRequest
            | AssessmentsControlSetsControlsControlIdEvidenceRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchImportEvidenceToAssessmentControlResponse, BatchImportEvidenceToAssessmentControlErrorBody]:
        """Adds one or more pieces of evidence to a control in an Audit Manager assessment. You can import manual
        evidence from any S3 bucket by specifying the S3 URI of the object. You can also upload a file from your
        browser, or enter plain text in response to a risk assessment question. The following restrictions apply to this
        action: manualEvidence can be only one of the following: evidenceFileName, s3ResourcePath, or textResponse
        Maximum size of an individual evidence file: 100 MB Number of daily manual evidence uploads per control: 100
        Supported file formats: See Supported file types for manual evidence in the Audit Manager User Guide For more
        information about Audit Manager service restrictions, see Quotas and restrictions for Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            control_id: The identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}/evidence"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("controlId", control_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsControlSetsControlsControlIdEvidenceRequest
                    | AssessmentsControlSetsControlsControlIdEvidenceRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchImportEvidenceToAssessmentControlResponse],
            error_mapper=batch_import_evidence_to_assessment_control_error_mapper,
            request_options=request_options,
        )

    async def get_evidence(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        evidence_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceResponse, GetEvidenceErrorBody]:
        """Gets information about a specified evidence item.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            evidence_id: The unique identifier for the evidence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence/{evidenceId}",
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("evidenceFolderId", evidence_folder_id),
                param[str]("evidenceId", evidence_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvidenceResponse],
            error_mapper=get_evidence_error_mapper,
            request_options=request_options,
        )

    async def get_evidence_by_evidence_folder(
        self,
        assessment_id: str,
        control_set_id: str,
        evidence_folder_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceByEvidenceFolderResponse, GetEvidenceByEvidenceFolderErrorBody]:
        """Gets all evidence from a specified evidence folder in Audit Manager.

        Args:
            assessment_id: The identifier for the assessment.
            control_set_id: The identifier for the control set.
            evidence_folder_id: The unique identifier for the folder that the evidence is stored in.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("evidenceFolderId", evidence_folder_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEvidenceByEvidenceFolderResponse],
            error_mapper=get_evidence_by_evidence_folder_error_mapper,
            request_options=request_options,
        )

    async def get_evidence_folders_by_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEvidenceFoldersByAssessmentControlResponse, GetEvidenceFoldersByAssessmentControlErrorBody]:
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
            error_mapper=get_evidence_folders_by_assessment_control_error_mapper,
            request_options=request_options,
        )
