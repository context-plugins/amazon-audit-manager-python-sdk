<!-- Generated file — do not edit; regenerated with the SDK. -->

# SettingsApi — operations

Accessor: `client.settings_api` · Source: `amazon_audit_manager/apis/settings_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.settings_api.get_settings

- **Route**: `GET /settings/{attribute}`
- **Auth**: `sigv4`
- **Signature**: `def get_settings(attribute: AttributeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attribute`
- **Params**: `attribute` — path
- **Returns (parsed)**: `GetSettingsResponse`
- **Returns (raw)**: `ApiResult[GetSettingsResponse, GetSettingsErrorBody]`
- **Error**: `GetSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttributeOrStr` | `amazon_audit_manager/models/enums/attribute.py` |
| `GetSettingsResponse` | `amazon_audit_manager/models/get_settings_response.py` |
| `GetSettingsErrorBody` | `amazon_audit_manager/errors/get_settings_error.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.settings_api.update_settings

- **Route**: `PUT /settings`
- **Auth**: `sigv4`
- **Signature**: `def update_settings(*, body: SettingsRequest | SettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateSettingsResponse`
- **Returns (raw)**: `ApiResult[UpdateSettingsResponse, UpdateSettingsErrorBody]`
- **Error**: `UpdateSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SettingsRequest` | `amazon_audit_manager/models/settings_request.py` |
| `SettingsRequestDict` | `amazon_audit_manager/models/settings_request.py` |
| `UpdateSettingsResponse` | `amazon_audit_manager/models/update_settings_response.py` |
| `UpdateSettingsErrorBody` | `amazon_audit_manager/errors/update_settings_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

