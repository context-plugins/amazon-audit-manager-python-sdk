<!-- Generated file — do not edit; regenerated with the SDK. -->

# InsightsApi — operations

Accessor: `client.insights_api` · Source: `amazon_audit_manager/apis/insights_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.insights_api.get_insights

- **Route**: `GET /insights`
- **Auth**: `sigv4`
- **Signature**: `def get_insights(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetInsightsResponse`
- **Returns (raw)**: `ApiResult[GetInsightsResponse, GetInsightsErrorBody]`
- **Error**: `GetInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInsightsResponse` | `amazon_audit_manager/models/get_insights_response.py` |
| `GetInsightsErrorBody` | `amazon_audit_manager/errors/get_insights_error.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.insights_api.get_insights_by_assessment

- **Route**: `GET /insights/assessments/{assessmentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_insights_by_assessment(assessment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId`
- **Returns (parsed)**: `GetInsightsByAssessmentResponse`
- **Returns (raw)**: `ApiResult[GetInsightsByAssessmentResponse, GetInsightsByAssessmentErrorBody]`
- **Error**: `GetInsightsByAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInsightsByAssessmentResponse` | `amazon_audit_manager/models/get_insights_by_assessment_response.py` |
| `GetInsightsByAssessmentErrorBody` | `amazon_audit_manager/errors/get_insights_by_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.insights_api.list_assessment_control_insights_by_control_domain

- **Route**: `GET /insights/controls-by-assessment`
- **Auth**: `sigv4`
- **Signature**: `def list_assessment_control_insights_by_control_domain(control_domain_id: str, assessment_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `control_domain_id`, `assessment_id`
- **Params**: `control_domain_id` — query `controlDomainId` · `assessment_id` — query `assessmentId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAssessmentControlInsightsByControlDomainResponse`
- **Returns (raw)**: `ApiResult[ListAssessmentControlInsightsByControlDomainResponse, ListAssessmentControlInsightsByControlDomainErrorBody]`
- **Error**: `ListAssessmentControlInsightsByControlDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAssessmentControlInsightsByControlDomainResponse` | `amazon_audit_manager/models/list_assessment_control_insights_by_control_domain_response.py` |
| `ListAssessmentControlInsightsByControlDomainErrorBody` | `amazon_audit_manager/errors/list_assessment_control_insights_by_control_domain_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.insights_api.list_control_domain_insights

- **Route**: `GET /insights/control-domains`
- **Auth**: `sigv4`
- **Signature**: `def list_control_domain_insights(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListControlDomainInsightsResponse`
- **Returns (raw)**: `ApiResult[ListControlDomainInsightsResponse, ListControlDomainInsightsErrorBody]`
- **Error**: `ListControlDomainInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListControlDomainInsightsResponse` | `amazon_audit_manager/models/list_control_domain_insights_response.py` |
| `ListControlDomainInsightsErrorBody` | `amazon_audit_manager/errors/list_control_domain_insights_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.insights_api.list_control_domain_insights_by_assessment

- **Route**: `GET /insights/control-domains-by-assessment`
- **Auth**: `sigv4`
- **Signature**: `def list_control_domain_insights_by_assessment(assessment_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — query `assessmentId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListControlDomainInsightsByAssessmentResponse`
- **Returns (raw)**: `ApiResult[ListControlDomainInsightsByAssessmentResponse, ListControlDomainInsightsByAssessmentErrorBody]`
- **Error**: `ListControlDomainInsightsByAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListControlDomainInsightsByAssessmentResponse` | `amazon_audit_manager/models/list_control_domain_insights_by_assessment_response.py` |
| `ListControlDomainInsightsByAssessmentErrorBody` | `amazon_audit_manager/errors/list_control_domain_insights_by_assessment_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.insights_api.list_control_insights_by_control_domain

- **Route**: `GET /insights/controls`
- **Auth**: `sigv4`
- **Signature**: `def list_control_insights_by_control_domain(control_domain_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `control_domain_id`
- **Params**: `control_domain_id` — query `controlDomainId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListControlInsightsByControlDomainResponse`
- **Returns (raw)**: `ApiResult[ListControlInsightsByControlDomainResponse, ListControlInsightsByControlDomainErrorBody]`
- **Error**: `ListControlInsightsByControlDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListControlInsightsByControlDomainResponse` | `amazon_audit_manager/models/list_control_insights_by_control_domain_response.py` |
| `ListControlInsightsByControlDomainErrorBody` | `amazon_audit_manager/errors/list_control_insights_by_control_domain_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

