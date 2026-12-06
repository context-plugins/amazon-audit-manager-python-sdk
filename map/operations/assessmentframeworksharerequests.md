<!-- Generated file — do not edit; regenerated with the SDK. -->

# Assessmentframeworksharerequests — operations

Accessor: `client.assessmentframeworksharerequests` · Source: `amazon_audit_manager/apis/assessmentframeworksharerequests.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.assessmentframeworksharerequests.delete_assessment_framework_share

- **Route**: `DELETE /assessmentFrameworkShareRequests/{requestId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_assessment_framework_share(request_id: str, request_type: RequestTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `request_id`, `request_type`
- **Params**: `request_id` — path `requestId` · `request_type` — query `requestType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAssessmentFrameworkShareErrorBody]`
- **Error**: `DeleteAssessmentFrameworkShareErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RequestTypeOrStr` | `amazon_audit_manager/models/enums/request_type.py` |
| `DeleteAssessmentFrameworkShareErrorBody` | `amazon_audit_manager/errors/delete_assessment_framework_share_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.assessmentframeworksharerequests.list_assessment_framework_share_requests

- **Route**: `GET /assessmentFrameworkShareRequests`
- **Auth**: `sigv4`
- **Signature**: `def list_assessment_framework_share_requests(request_type: RequestTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `request_type`
- **Params**: `request_type` — query `requestType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAssessmentFrameworkShareRequestsResponse`
- **Returns (raw)**: `ApiResult[ListAssessmentFrameworkShareRequestsResponse, ListAssessmentFrameworkShareRequestsErrorBody]`
- **Error**: `ListAssessmentFrameworkShareRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RequestTypeOrStr` | `amazon_audit_manager/models/enums/request_type.py` |
| `ListAssessmentFrameworkShareRequestsResponse` | `amazon_audit_manager/models/list_assessment_framework_share_requests_response.py` |
| `ListAssessmentFrameworkShareRequestsErrorBody` | `amazon_audit_manager/errors/list_assessment_framework_share_requests_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.assessmentframeworksharerequests.update_assessment_framework_share

- **Route**: `PUT /assessmentFrameworkShareRequests/{requestId}`
- **Auth**: `sigv4`
- **Signature**: `def update_assessment_framework_share(request_id: str, *, body: AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `request_id`
- **Params**: `request_id` — path `requestId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAssessmentFrameworkShareResponse`
- **Returns (raw)**: `ApiResult[UpdateAssessmentFrameworkShareResponse, UpdateAssessmentFrameworkShareErrorBody]`
- **Error**: `UpdateAssessmentFrameworkShareErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentFrameworkShareRequestsRequest` | `amazon_audit_manager/models/assessment_framework_share_requests_request.py` |
| `AssessmentFrameworkShareRequestsRequestDict` | `amazon_audit_manager/models/assessment_framework_share_requests_request.py` |
| `UpdateAssessmentFrameworkShareResponse` | `amazon_audit_manager/models/update_assessment_framework_share_response.py` |
| `UpdateAssessmentFrameworkShareErrorBody` | `amazon_audit_manager/errors/update_assessment_framework_share_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_audit_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

