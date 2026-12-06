<!-- Generated file — do not edit; regenerated with the SDK. -->

# Controls — operations

Accessor: `client.controls` · Source: `amazon_audit_manager/apis/controls.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.controls.create_control

- **Route**: `POST /controls`
- **Auth**: `sigv4`
- **Signature**: `def create_control(*, body: ControlsRequest | ControlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateControlResponse`
- **Returns (raw)**: `ApiResult[CreateControlResponse, CreateControlErrorBody]`
- **Error**: `CreateControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ControlsRequest` | `amazon_audit_manager/models/controls_request.py` |
| `ControlsRequestDict` | `amazon_audit_manager/models/controls_request.py` |
| `CreateControlResponse` | `amazon_audit_manager/models/create_control_response.py` |
| `CreateControlErrorBody` | `amazon_audit_manager/errors/create_control_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_audit_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.controls.delete_control

- **Route**: `DELETE /controls/{controlId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_control(control_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `control_id`
- **Params**: `control_id` — path `controlId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteControlErrorBody]`
- **Error**: `DeleteControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteControlErrorBody` | `amazon_audit_manager/errors/delete_control_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.controls.get_control

- **Route**: `GET /controls/{controlId}`
- **Auth**: `sigv4`
- **Signature**: `def get_control(control_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `control_id`
- **Params**: `control_id` — path `controlId`
- **Returns (parsed)**: `GetControlResponse`
- **Returns (raw)**: `ApiResult[GetControlResponse, GetControlErrorBody]`
- **Error**: `GetControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetControlResponse` | `amazon_audit_manager/models/get_control_response.py` |
| `GetControlErrorBody` | `amazon_audit_manager/errors/get_control_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.controls.list_controls

- **Route**: `GET /controls`
- **Auth**: `sigv4`
- **Signature**: `def list_controls(control_type: ControlTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, control_catalog_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `control_type`
- **Params**: `control_type` — query `controlType` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `control_catalog_id` — query `controlCatalogId`
- **Returns (parsed)**: `ListControlsResponse`
- **Returns (raw)**: `ApiResult[ListControlsResponse, ListControlsErrorBody]`
- **Error**: `ListControlsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ControlTypeOrStr` | `amazon_audit_manager/models/enums/control_type.py` |
| `ListControlsResponse` | `amazon_audit_manager/models/list_controls_response.py` |
| `ListControlsErrorBody` | `amazon_audit_manager/errors/list_controls_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.controls.update_assessment_control

- **Route**: `PUT /assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}`
- **Auth**: `sigv4`
- **Signature**: `def update_assessment_control(assessment_id: str, control_set_id: str, control_id: str, *, body: AssessmentsControlSetsControlsControlIdRequest | AssessmentsControlSetsControlsControlIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`, `control_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `control_id` — path `controlId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAssessmentControlResponse`
- **Returns (raw)**: `ApiResult[UpdateAssessmentControlResponse, UpdateAssessmentControlErrorBody]`
- **Error**: `UpdateAssessmentControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsControlSetsControlsControlIdRequest` | `amazon_audit_manager/models/assessments_control_sets_controls_control_id_request.py` |
| `AssessmentsControlSetsControlsControlIdRequestDict` | `amazon_audit_manager/models/assessments_control_sets_controls_control_id_request.py` |
| `UpdateAssessmentControlResponse` | `amazon_audit_manager/models/update_assessment_control_response.py` |
| `UpdateAssessmentControlErrorBody` | `amazon_audit_manager/errors/update_assessment_control_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.controls.update_control

- **Route**: `PUT /controls/{controlId}`
- **Auth**: `sigv4`
- **Signature**: `def update_control(control_id: str, *, body: ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `control_id`
- **Params**: `control_id` — path `controlId` · `body` — JSON body
- **Returns (parsed)**: `UpdateControlResponse`
- **Returns (raw)**: `ApiResult[UpdateControlResponse, UpdateControlErrorBody]`
- **Error**: `UpdateControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ControlsRequestUpdateControl` | `amazon_audit_manager/models/controls_request_update_control.py` |
| `ControlsRequestUpdateControlDict` | `amazon_audit_manager/models/controls_request_update_control.py` |
| `UpdateControlResponse` | `amazon_audit_manager/models/update_control_response.py` |
| `UpdateControlErrorBody` | `amazon_audit_manager/errors/update_control_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

