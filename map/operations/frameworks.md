<!-- Generated file — do not edit; regenerated with the SDK. -->

# Frameworks — operations

Accessor: `client.frameworks` · Source: `amazon_audit_manager/apis/frameworks.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.frameworks.create_assessment_framework

- **Route**: `POST /assessmentFrameworks`
- **Auth**: `sigv4`
- **Signature**: `def create_assessment_framework(*, body: AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAssessmentFrameworkResponse`
- **Returns (raw)**: `ApiResult[CreateAssessmentFrameworkResponse, CreateAssessmentFrameworkErrorBody]`
- **Error**: `CreateAssessmentFrameworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentFrameworksRequest` | `amazon_audit_manager/models/assessment_frameworks_request.py` |
| `AssessmentFrameworksRequestDict` | `amazon_audit_manager/models/assessment_frameworks_request.py` |
| `CreateAssessmentFrameworkResponse` | `amazon_audit_manager/models/create_assessment_framework_response.py` |
| `CreateAssessmentFrameworkErrorBody` | `amazon_audit_manager/errors/create_assessment_framework_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_audit_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.frameworks.delete_assessment_framework

- **Route**: `DELETE /assessmentFrameworks/{frameworkId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_assessment_framework(framework_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `framework_id`
- **Params**: `framework_id` — path `frameworkId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAssessmentFrameworkErrorBody]`
- **Error**: `DeleteAssessmentFrameworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAssessmentFrameworkErrorBody` | `amazon_audit_manager/errors/delete_assessment_framework_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.frameworks.get_assessment_framework

- **Route**: `GET /assessmentFrameworks/{frameworkId}`
- **Auth**: `sigv4`
- **Signature**: `def get_assessment_framework(framework_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `framework_id`
- **Params**: `framework_id` — path `frameworkId`
- **Returns (parsed)**: `GetAssessmentFrameworkResponse`
- **Returns (raw)**: `ApiResult[GetAssessmentFrameworkResponse, GetAssessmentFrameworkErrorBody]`
- **Error**: `GetAssessmentFrameworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAssessmentFrameworkResponse` | `amazon_audit_manager/models/get_assessment_framework_response.py` |
| `GetAssessmentFrameworkErrorBody` | `amazon_audit_manager/errors/get_assessment_framework_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.frameworks.list_assessment_frameworks

- **Route**: `GET /assessmentFrameworks`
- **Auth**: `sigv4`
- **Signature**: `def list_assessment_frameworks(framework_type: FrameworkTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `framework_type`
- **Params**: `framework_type` — query `frameworkType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAssessmentFrameworksResponse`
- **Returns (raw)**: `ApiResult[ListAssessmentFrameworksResponse, ListAssessmentFrameworksErrorBody]`
- **Error**: `ListAssessmentFrameworksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FrameworkTypeOrStr` | `amazon_audit_manager/models/enums/framework_type.py` |
| `ListAssessmentFrameworksResponse` | `amazon_audit_manager/models/list_assessment_frameworks_response.py` |
| `ListAssessmentFrameworksErrorBody` | `amazon_audit_manager/errors/list_assessment_frameworks_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.frameworks.update_assessment_framework

- **Route**: `PUT /assessmentFrameworks/{frameworkId}`
- **Auth**: `sigv4`
- **Signature**: `def update_assessment_framework(framework_id: str, *, body: AssessmentFrameworksRequestUpdateAssessmentFramework | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `framework_id`
- **Params**: `framework_id` — path `frameworkId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAssessmentFrameworkResponse`
- **Returns (raw)**: `ApiResult[UpdateAssessmentFrameworkResponse, UpdateAssessmentFrameworkErrorBody]`
- **Error**: `UpdateAssessmentFrameworkErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentFrameworksRequestUpdateAssessmentFramework` | `amazon_audit_manager/models/assessment_frameworks_request_update_assessment_framework.py` |
| `AssessmentFrameworksRequestUpdateAssessmentFrameworkDict` | `amazon_audit_manager/models/assessment_frameworks_request_update_assessment_framework.py` |
| `UpdateAssessmentFrameworkResponse` | `amazon_audit_manager/models/update_assessment_framework_response.py` |
| `UpdateAssessmentFrameworkErrorBody` | `amazon_audit_manager/errors/update_assessment_framework_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_audit_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

