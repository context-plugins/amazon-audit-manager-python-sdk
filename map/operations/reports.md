<!-- Generated file — do not edit; regenerated with the SDK. -->

# Reports — operations

Accessor: `client.reports` · Source: `amazon_audit_manager/apis/reports.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reports.create_assessment_report

- **Route**: `POST /assessments/{assessmentId}/reports`
- **Auth**: `sigv4`
- **Signature**: `def create_assessment_report(assessment_id: str, *, body: AssessmentsReportsRequest | AssessmentsReportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`
- **Params**: `assessment_id` — path `assessmentId` · `body` — JSON body
- **Returns (parsed)**: `CreateAssessmentReportResponse`
- **Returns (raw)**: `ApiResult[CreateAssessmentReportResponse, CreateAssessmentReportErrorBody]`
- **Error**: `CreateAssessmentReportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssessmentsReportsRequest` | `amazon_audit_manager/models/assessments_reports_request.py` |
| `AssessmentsReportsRequestDict` | `amazon_audit_manager/models/assessments_reports_request.py` |
| `CreateAssessmentReportResponse` | `amazon_audit_manager/models/create_assessment_report_response.py` |
| `CreateAssessmentReportErrorBody` | `amazon_audit_manager/errors/create_assessment_report_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.reports.delete_assessment_report

- **Route**: `DELETE /assessments/{assessmentId}/reports/{assessmentReportId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_assessment_report(assessment_id: str, assessment_report_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `assessment_id`, `assessment_report_id`
- **Params**: `assessment_id` — path `assessmentId` · `assessment_report_id` — path `assessmentReportId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAssessmentReportErrorBody]`
- **Error**: `DeleteAssessmentReportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAssessmentReportErrorBody` | `amazon_audit_manager/errors/delete_assessment_report_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.reports.list_assessment_reports

- **Route**: `GET /assessmentReports`
- **Auth**: `sigv4`
- **Signature**: `def list_assessment_reports(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAssessmentReportsResponse`
- **Returns (raw)**: `ApiResult[ListAssessmentReportsResponse, ListAssessmentReportsErrorBody]`
- **Error**: `ListAssessmentReportsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAssessmentReportsResponse` | `amazon_audit_manager/models/list_assessment_reports_response.py` |
| `ListAssessmentReportsErrorBody` | `amazon_audit_manager/errors/list_assessment_reports_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

