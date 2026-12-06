<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_audit_manager/apis/operations.py` · 16 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_assessment_report_evidence_folder

- **Route**: `PUT /assessments/{assessmentId}/associateToAssessmentReport`
- **Auth**: `sigv4`
- **Signature**: `def associate_assessment_report_evidence_folder(assessment_id: str, *, body: AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateAssessmentReportEvidenceFolderErrorBody]`
- **Error**: `AssociateAssessmentReportEvidenceFolderErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsAssociateToAssessmentReportRequest` | `amazon_audit_manager/models/assessments_associate_to_assessment_report_request.py` |
| `AssessmentsAssociateToAssessmentReportRequestDict` | `amazon_audit_manager/models/assessments_associate_to_assessment_report_request.py` |
| `AssociateAssessmentReportEvidenceFolderErrorBody` | `amazon_audit_manager/errors/associate_assessment_report_evidence_folder_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.batch_associate_assessment_report_evidence

- **Route**: `PUT /assessments/{assessmentId}/batchAssociateToAssessmentReport`
- **Auth**: `sigv4`
- **Signature**: `def batch_associate_assessment_report_evidence(assessment_id: str, *, body: AssessmentsBatchAssociateToAssessmentReportRequest | AssessmentsBatchAssociateToAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `BatchAssociateAssessmentReportEvidenceResponse`
- **Returns (raw)**: `ApiResult[BatchAssociateAssessmentReportEvidenceResponse, BatchAssociateAssessmentReportEvidenceErrorBody]`
- **Error**: `BatchAssociateAssessmentReportEvidenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsBatchAssociateToAssessmentReportRequest` | `amazon_audit_manager/models/assessments_batch_associate_to_assessment_report_request.py` |
| `AssessmentsBatchAssociateToAssessmentReportRequestDict` | `amazon_audit_manager/models/assessments_batch_associate_to_assessment_report_request.py` |
| `BatchAssociateAssessmentReportEvidenceResponse` | `amazon_audit_manager/models/batch_associate_assessment_report_evidence_response.py` |
| `BatchAssociateAssessmentReportEvidenceErrorBody` | `amazon_audit_manager/errors/batch_associate_assessment_report_evidence_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.batch_disassociate_assessment_report_evidence

- **Route**: `PUT /assessments/{assessmentId}/batchDisassociateFromAssessmentReport`
- **Auth**: `sigv4`
- **Signature**: `def batch_disassociate_assessment_report_evidence(assessment_id: str, *, body: AssessmentsBatchDisassociateFromAssessmentReportRequest | AssessmentsBatchDisassociateFromAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `BatchDisassociateAssessmentReportEvidenceResponse`
- **Returns (raw)**: `ApiResult[BatchDisassociateAssessmentReportEvidenceResponse, BatchDisassociateAssessmentReportEvidenceErrorBody]`
- **Error**: `BatchDisassociateAssessmentReportEvidenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsBatchDisassociateFromAssessmentReportRequest` | `amazon_audit_manager/models/assessments_batch_disassociate_from_assessment_report_request.py` |
| `AssessmentsBatchDisassociateFromAssessmentReportRequestDict` | `amazon_audit_manager/models/assessments_batch_disassociate_from_assessment_report_request.py` |
| `BatchDisassociateAssessmentReportEvidenceResponse` | `amazon_audit_manager/models/batch_disassociate_assessment_report_evidence_response.py` |
| `BatchDisassociateAssessmentReportEvidenceErrorBody` | `amazon_audit_manager/errors/batch_disassociate_assessment_report_evidence_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.disassociate_assessment_report_evidence_folder

- **Route**: `PUT /assessments/{assessmentId}/disassociateFromAssessmentReport`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_assessment_report_evidence_folder(assessment_id: str, *, body: AssessmentsDisassociateFromAssessmentReportRequest | AssessmentsDisassociateFromAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateAssessmentReportEvidenceFolderErrorBody]`
- **Error**: `DisassociateAssessmentReportEvidenceFolderErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsDisassociateFromAssessmentReportRequest` | `amazon_audit_manager/models/assessments_disassociate_from_assessment_report_request.py` |
| `AssessmentsDisassociateFromAssessmentReportRequestDict` | `amazon_audit_manager/models/assessments_disassociate_from_assessment_report_request.py` |
| `DisassociateAssessmentReportEvidenceFolderErrorBody` | `amazon_audit_manager/errors/disassociate_assessment_report_evidence_folder_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.get_assessment_report_url

- **Route**: `GET /assessments/{assessmentId}/reports/{assessmentReportId}/url`
- **Auth**: `sigv4`
- **Signature**: `def get_assessment_report_url(assessment_report_id: str, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_report_id`, `assessment_id`
- **Params**: `assessment_report_id` — path `assessmentReportId` · `assessment_id` — path `assessmentId`
- **Returns (parsed)**: `GetAssessmentReportUrlResponse`
- **Returns (raw)**: `ApiResult[GetAssessmentReportUrlResponse, GetAssessmentReportUrlErrorBody]`
- **Error**: `GetAssessmentReportUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAssessmentReportUrlResponse` | `amazon_audit_manager/models/get_assessment_report_url_response.py` |
| `GetAssessmentReportUrlErrorBody` | `amazon_audit_manager/errors/get_assessment_report_url_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.get_change_logs

- **Route**: `GET /assessments/{assessmentId}/changelogs`
- **Auth**: `sigv4`
- **Signature**: `def get_change_logs(assessment_id: str, *, control_set_id: str | None = None, control_id: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — query `controlSetId` · `control_id` — query `controlId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `GetChangeLogsResponse`
- **Returns (raw)**: `ApiResult[GetChangeLogsResponse, GetChangeLogsErrorBody]`
- **Error**: `GetChangeLogsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetChangeLogsResponse` | `amazon_audit_manager/models/get_change_logs_response.py` |
| `GetChangeLogsErrorBody` | `amazon_audit_manager/errors/get_change_logs_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.get_evidence_file_upload_url

- **Route**: `GET /evidenceFileUploadUrl`
- **Auth**: `sigv4`
- **Signature**: `def get_evidence_file_upload_url(file_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_name`
- **Params**: `file_name` — query `fileName`
- **Returns (parsed)**: `GetEvidenceFileUploadUrlResponse`
- **Returns (raw)**: `ApiResult[GetEvidenceFileUploadUrlResponse, GetEvidenceFileUploadUrlErrorBody]`
- **Error**: `GetEvidenceFileUploadUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvidenceFileUploadUrlResponse` | `amazon_audit_manager/models/get_evidence_file_upload_url_response.py` |
| `GetEvidenceFileUploadUrlErrorBody` | `amazon_audit_manager/errors/get_evidence_file_upload_url_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_audit_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.get_evidence_folder

- **Route**: `GET /assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}`
- **Auth**: `sigv4`
- **Signature**: `def get_evidence_folder(assessment_id: str, control_set_id: str, evidence_folder_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`, `evidence_folder_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `evidence_folder_id` — path `evidenceFolderId`
- **Returns (parsed)**: `GetEvidenceFolderResponse`
- **Returns (raw)**: `ApiResult[GetEvidenceFolderResponse, GetEvidenceFolderErrorBody]`
- **Error**: `GetEvidenceFolderErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvidenceFolderResponse` | `amazon_audit_manager/models/get_evidence_folder_response.py` |
| `GetEvidenceFolderErrorBody` | `amazon_audit_manager/errors/get_evidence_folder_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.get_evidence_folders_by_assessment

- **Route**: `GET /assessments/{assessmentId}/evidenceFolders`
- **Auth**: `sigv4`
- **Signature**: `def get_evidence_folders_by_assessment(assessment_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `GetEvidenceFoldersByAssessmentResponse`
- **Returns (raw)**: `ApiResult[GetEvidenceFoldersByAssessmentResponse, GetEvidenceFoldersByAssessmentErrorBody]`
- **Error**: `GetEvidenceFoldersByAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvidenceFoldersByAssessmentResponse` | `amazon_audit_manager/models/get_evidence_folders_by_assessment_response.py` |
| `GetEvidenceFoldersByAssessmentErrorBody` | `amazon_audit_manager/errors/get_evidence_folders_by_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.get_evidence_folders_by_assessment_control2

- **Route**: `GET /assessments/{assessmentId}/evidenceFolders-by-assessment-control/{controlSetId}/{controlId}`
- **Auth**: `sigv4`
- **Signature**: `def get_evidence_folders_by_assessment_control2(assessment_id: str, control_set_id: str, control_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`, `control_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `control_id` — path `controlId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `GetEvidenceFoldersByAssessmentControlResponse`
- **Returns (raw)**: `ApiResult[GetEvidenceFoldersByAssessmentControlResponse, GetEvidenceFoldersByAssessmentControl2ErrorBody]`
- **Error**: `GetEvidenceFoldersByAssessmentControl2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvidenceFoldersByAssessmentControlResponse` | `amazon_audit_manager/models/get_evidence_folders_by_assessment_control_response.py` |
| `GetEvidenceFoldersByAssessmentControl2ErrorBody` | `amazon_audit_manager/errors/get_evidence_folders_by_assessment_control2_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.get_services_in_scope

- **Route**: `GET /services`
- **Auth**: `sigv4`
- **Signature**: `def get_services_in_scope(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetServicesInScopeResponse`
- **Returns (raw)**: `ApiResult[GetServicesInScopeResponse, GetServicesInScopeErrorBody]`
- **Error**: `GetServicesInScopeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetServicesInScopeResponse` | `amazon_audit_manager/models/get_services_in_scope_response.py` |
| `GetServicesInScopeErrorBody` | `amazon_audit_manager/errors/get_services_in_scope_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.list_keywords_for_data_source

- **Route**: `GET /dataSourceKeywords`
- **Auth**: `sigv4`
- **Signature**: `def list_keywords_for_data_source(source: SourceOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `source`
- **Params**: `source` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListKeywordsForDataSourceResponse`
- **Returns (raw)**: `ApiResult[ListKeywordsForDataSourceResponse, ListKeywordsForDataSourceErrorBody]`
- **Error**: `ListKeywordsForDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SourceOrStr` | `amazon_audit_manager/models/enums/source.py` |
| `ListKeywordsForDataSourceResponse` | `amazon_audit_manager/models/list_keywords_for_data_source_response.py` |
| `ListKeywordsForDataSourceErrorBody` | `amazon_audit_manager/errors/list_keywords_for_data_source_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.list_notifications

- **Route**: `GET /notifications`
- **Auth**: `sigv4`
- **Signature**: `def list_notifications(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListNotificationsResponse`
- **Returns (raw)**: `ApiResult[ListNotificationsResponse, ListNotificationsErrorBody]`
- **Error**: `ListNotificationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListNotificationsResponse` | `amazon_audit_manager/models/list_notifications_response.py` |
| `ListNotificationsErrorBody` | `amazon_audit_manager/errors/list_notifications_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.start_assessment_framework_share

- **Route**: `POST /assessmentFrameworks/{frameworkId}/shareRequests`
- **Auth**: `sigv4`
- **Signature**: `def start_assessment_framework_share(framework_id: str, *, body: AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `framework_id`
- **Params**: `framework_id` — path `frameworkId` · `body` — JSON body
- **Returns (parsed)**: `StartAssessmentFrameworkShareResponse`
- **Returns (raw)**: `ApiResult[StartAssessmentFrameworkShareResponse, StartAssessmentFrameworkShareErrorBody]`
- **Error**: `StartAssessmentFrameworkShareErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentFrameworksShareRequestsRequest` | `amazon_audit_manager/models/assessment_frameworks_share_requests_request.py` |
| `AssessmentFrameworksShareRequestsRequestDict` | `amazon_audit_manager/models/assessment_frameworks_share_requests_request.py` |
| `StartAssessmentFrameworkShareResponse` | `amazon_audit_manager/models/start_assessment_framework_share_response.py` |
| `StartAssessmentFrameworkShareErrorBody` | `amazon_audit_manager/errors/start_assessment_framework_share_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.update_assessment_control_set_status

- **Route**: `PUT /assessments/{assessmentId}/controlSets/{controlSetId}/status`
- **Auth**: `sigv4`
- **Signature**: `def update_assessment_control_set_status(assessment_id: str, control_set_id: str, *, body: AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAssessmentControlSetStatusResponse`
- **Returns (raw)**: `ApiResult[UpdateAssessmentControlSetStatusResponse, UpdateAssessmentControlSetStatusErrorBody]`
- **Error**: `UpdateAssessmentControlSetStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsControlSetsStatusRequest` | `amazon_audit_manager/models/assessments_control_sets_status_request.py` |
| `AssessmentsControlSetsStatusRequestDict` | `amazon_audit_manager/models/assessments_control_sets_status_request.py` |
| `UpdateAssessmentControlSetStatusResponse` | `amazon_audit_manager/models/update_assessment_control_set_status_response.py` |
| `UpdateAssessmentControlSetStatusErrorBody` | `amazon_audit_manager/errors/update_assessment_control_set_status_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.operations.validate_assessment_report_integrity

- **Route**: `POST /assessmentReports/integrity`
- **Auth**: `sigv4`
- **Signature**: `def validate_assessment_report_integrity(*, body: AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ValidateAssessmentReportIntegrityResponse`
- **Returns (raw)**: `ApiResult[ValidateAssessmentReportIntegrityResponse, ValidateAssessmentReportIntegrityErrorBody]`
- **Error**: `ValidateAssessmentReportIntegrityErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentReportsIntegrityRequest` | `amazon_audit_manager/models/assessment_reports_integrity_request.py` |
| `AssessmentReportsIntegrityRequestDict` | `amazon_audit_manager/models/assessment_reports_integrity_request.py` |
| `ValidateAssessmentReportIntegrityResponse` | `amazon_audit_manager/models/validate_assessment_report_integrity_response.py` |
| `ValidateAssessmentReportIntegrityErrorBody` | `amazon_audit_manager/errors/validate_assessment_report_integrity_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

