<!-- Generated file — do not edit; regenerated with the SDK. -->

# Assessments — operations

Accessor: `client.assessments` · Source: `amazon_audit_manager/apis/assessments.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.assessments.create_assessment

- **Route**: `POST /assessments`
- **Auth**: `sigv4`
- **Signature**: `def create_assessment(*, body: AssessmentsRequest | AssessmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAssessmentResponse`
- **Returns (raw)**: `ApiResult[CreateAssessmentResponse, CreateAssessmentErrorBody]`
- **Error**: `CreateAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsRequest` | `amazon_audit_manager/models/assessments_request.py` |
| `AssessmentsRequestDict` | `amazon_audit_manager/models/assessments_request.py` |
| `CreateAssessmentResponse` | `amazon_audit_manager/models/create_assessment_response.py` |
| `CreateAssessmentErrorBody` | `amazon_audit_manager/errors/create_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_audit_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_audit_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.assessments.delete_assessment

- **Route**: `DELETE /assessments/{assessmentId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_assessment(assessment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAssessmentErrorBody]`
- **Error**: `DeleteAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAssessmentErrorBody` | `amazon_audit_manager/errors/delete_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.assessments.get_assessment

- **Route**: `GET /assessments/{assessmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_assessment(assessment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId`
- **Returns (parsed)**: `GetAssessmentResponse`
- **Returns (raw)**: `ApiResult[GetAssessmentResponse, GetAssessmentErrorBody]`
- **Error**: `GetAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAssessmentResponse` | `amazon_audit_manager/models/get_assessment_response.py` |
| `GetAssessmentErrorBody` | `amazon_audit_manager/errors/get_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.assessments.list_assessments

- **Route**: `GET /assessments`
- **Auth**: `sigv4`
- **Signature**: `def list_assessments(*, status: StatusListAssessmentsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAssessmentsResponse`
- **Returns (raw)**: `ApiResult[ListAssessmentsResponse, ListAssessmentsErrorBody]`
- **Error**: `ListAssessmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListAssessmentsOrStr` | `amazon_audit_manager/models/enums/status_list_assessments.py` |
| `ListAssessmentsResponse` | `amazon_audit_manager/models/list_assessments_response.py` |
| `ListAssessmentsErrorBody` | `amazon_audit_manager/errors/list_assessments_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.assessments.update_assessment

- **Route**: `PUT /assessments/{assessmentId}`
- **Auth**: `sigv4`
- **Signature**: `def update_assessment(assessment_id: str, *, body: AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAssessmentResponse`
- **Returns (raw)**: `ApiResult[UpdateAssessmentResponse, UpdateAssessmentErrorBody]`
- **Error**: `UpdateAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsRequestUpdateAssessment` | `amazon_audit_manager/models/assessments_request_update_assessment.py` |
| `AssessmentsRequestUpdateAssessmentDict` | `amazon_audit_manager/models/assessments_request_update_assessment.py` |
| `UpdateAssessmentResponse` | `amazon_audit_manager/models/update_assessment_response.py` |
| `UpdateAssessmentErrorBody` | `amazon_audit_manager/errors/update_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_audit_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_audit_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.assessments.update_assessment_status

- **Route**: `PUT /assessments/{assessmentId}/status`
- **Auth**: `sigv4`
- **Signature**: `def update_assessment_status(assessment_id: str, *, body: AssessmentsStatusRequest | AssessmentsStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAssessmentStatusResponse`
- **Returns (raw)**: `ApiResult[UpdateAssessmentStatusResponse, UpdateAssessmentStatusErrorBody]`
- **Error**: `UpdateAssessmentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsStatusRequest` | `amazon_audit_manager/models/assessments_status_request.py` |
| `AssessmentsStatusRequestDict` | `amazon_audit_manager/models/assessments_status_request.py` |
| `UpdateAssessmentStatusResponse` | `amazon_audit_manager/models/update_assessment_status_response.py` |
| `UpdateAssessmentStatusErrorBody` | `amazon_audit_manager/errors/update_assessment_status_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_audit_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

