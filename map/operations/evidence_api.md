<!-- Generated file — do not edit; regenerated with the SDK. -->

# EvidenceApi — operations

Accessor: `client.evidence_api` · Source: `amazon_audit_manager/apis/evidence_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.evidence_api.batch_import_evidence_to_assessment_control

- **Route**: `POST /assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}/evidence`
- **Auth**: `sigv4`
- **Signature**: `def batch_import_evidence_to_assessment_control(assessment_id: str, control_set_id: str, control_id: str, *, body: AssessmentsControlSetsControlsControlIdEvidenceRequest | AssessmentsControlSetsControlsControlIdEvidenceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`, `control_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `control_id` — path `controlId` · `body` — JSON body
- **Returns (parsed)**: `BatchImportEvidenceToAssessmentControlResponse`
- **Returns (raw)**: `ApiResult[BatchImportEvidenceToAssessmentControlResponse, BatchImportEvidenceToAssessmentControlErrorBody]`
- **Error**: `BatchImportEvidenceToAssessmentControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsControlSetsControlsControlIdEvidenceRequest` | `amazon_audit_manager/models/assessments_control_sets_controls_control_id_evidence_request.py` |
| `AssessmentsControlSetsControlsControlIdEvidenceRequestDict` | `amazon_audit_manager/models/assessments_control_sets_controls_control_id_evidence_request.py` |
| `BatchImportEvidenceToAssessmentControlResponse` | `amazon_audit_manager/models/batch_import_evidence_to_assessment_control_response.py` |
| `BatchImportEvidenceToAssessmentControlErrorBody` | `amazon_audit_manager/errors/batch_import_evidence_to_assessment_control_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_audit_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.evidence_api.get_evidence

- **Route**: `GET /assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence/{evidenceId}`
- **Auth**: `sigv4`
- **Signature**: `def get_evidence(assessment_id: str, control_set_id: str, evidence_folder_id: str, evidence_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`, `evidence_folder_id`, `evidence_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `evidence_folder_id` — path `evidenceFolderId` · `evidence_id` — path `evidenceId`
- **Returns (parsed)**: `GetEvidenceResponse`
- **Returns (raw)**: `ApiResult[GetEvidenceResponse, GetEvidenceErrorBody]`
- **Error**: `GetEvidenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvidenceResponse` | `amazon_audit_manager/models/get_evidence_response.py` |
| `GetEvidenceErrorBody` | `amazon_audit_manager/errors/get_evidence_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.evidence_api.get_evidence_by_evidence_folder

- **Route**: `GET /assessments/{assessmentId}/controlSets/{controlSetId}/evidenceFolders/{evidenceFolderId}/evidence`
- **Auth**: `sigv4`
- **Signature**: `def get_evidence_by_evidence_folder(assessment_id: str, control_set_id: str, evidence_folder_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`, `evidence_folder_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `evidence_folder_id` — path `evidenceFolderId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `GetEvidenceByEvidenceFolderResponse`
- **Returns (raw)**: `ApiResult[GetEvidenceByEvidenceFolderResponse, GetEvidenceByEvidenceFolderErrorBody]`
- **Error**: `GetEvidenceByEvidenceFolderErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvidenceByEvidenceFolderResponse` | `amazon_audit_manager/models/get_evidence_by_evidence_folder_response.py` |
| `GetEvidenceByEvidenceFolderErrorBody` | `amazon_audit_manager/errors/get_evidence_by_evidence_folder_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.evidence_api.get_evidence_folders_by_assessment_control

- **Route**: `GET /assessments/{assessmentId}/evidenceFolders-by-assessment-control/{controlSetId}/{controlId}`
- **Auth**: `sigv4`
- **Signature**: `def get_evidence_folders_by_assessment_control(assessment_id: str, control_set_id: str, control_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `control_set_id`, `control_id`
- **Params**: `assessment_id` — path `assessmentId` · `control_set_id` — path `controlSetId` · `control_id` — path `controlId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `GetEvidenceFoldersByAssessmentControlResponse`
- **Returns (raw)**: `ApiResult[GetEvidenceFoldersByAssessmentControlResponse, GetEvidenceFoldersByAssessmentControlErrorBody]`
- **Error**: `GetEvidenceFoldersByAssessmentControlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvidenceFoldersByAssessmentControlResponse` | `amazon_audit_manager/models/get_evidence_folders_by_assessment_control_response.py` |
| `GetEvidenceFoldersByAssessmentControlErrorBody` | `amazon_audit_manager/errors/get_evidence_folders_by_assessment_control_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

