<!-- Generated file — do not edit; regenerated with the SDK. -->

# Delegations — operations

Accessor: `client.delegations` · Source: `amazon_audit_manager/apis/delegations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delegations.batch_create_delegation_by_assessment

- **Route**: `POST /assessments/{assessmentId}/delegations`
- **Auth**: `sigv4`
- **Signature**: `def batch_create_delegation_by_assessment(assessment_id: str, *, body: AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `BatchCreateDelegationByAssessmentResponse`
- **Returns (raw)**: `ApiResult[BatchCreateDelegationByAssessmentResponse, BatchCreateDelegationByAssessmentErrorBody]`
- **Error**: `BatchCreateDelegationByAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsDelegationsRequest` | `amazon_audit_manager/models/assessments_delegations_request.py` |
| `AssessmentsDelegationsRequestDict` | `amazon_audit_manager/models/assessments_delegations_request.py` |
| `BatchCreateDelegationByAssessmentResponse` | `amazon_audit_manager/models/batch_create_delegation_by_assessment_response.py` |
| `BatchCreateDelegationByAssessmentErrorBody` | `amazon_audit_manager/errors/batch_create_delegation_by_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.delegations.batch_delete_delegation_by_assessment

- **Route**: `PUT /assessments/{assessmentId}/delegations`
- **Auth**: `sigv4`
- **Signature**: `def batch_delete_delegation_by_assessment(assessment_id: str, *, body: AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `BatchDeleteDelegationByAssessmentResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteDelegationByAssessmentResponse, BatchDeleteDelegationByAssessmentErrorBody]`
- **Error**: `BatchDeleteDelegationByAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment` | `amazon_audit_manager/models/assessments_delegations_request_batch_delete_delegation_by_assessment.py` |
| `AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict` | `amazon_audit_manager/models/assessments_delegations_request_batch_delete_delegation_by_assessment.py` |
| `BatchDeleteDelegationByAssessmentResponse` | `amazon_audit_manager/models/batch_delete_delegation_by_assessment_response.py` |
| `BatchDeleteDelegationByAssessmentErrorBody` | `amazon_audit_manager/errors/batch_delete_delegation_by_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.delegations.get_delegations

- **Route**: `GET /delegations`
- **Auth**: `sigv4`
- **Signature**: `def get_delegations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `GetDelegationsResponse`
- **Returns (raw)**: `ApiResult[GetDelegationsResponse, GetDelegationsErrorBody]`
- **Error**: `GetDelegationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDelegationsResponse` | `amazon_audit_manager/models/get_delegations_response.py` |
| `GetDelegationsErrorBody` | `amazon_audit_manager/errors/get_delegations_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

