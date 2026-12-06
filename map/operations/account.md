<!-- Generated file — do not edit; regenerated with the SDK. -->

# Account — operations

Accessor: `client.account` · Source: `amazon_audit_manager/apis/account.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account.deregister_account

- **Route**: `POST /account/deregisterAccount`
- **Auth**: `sigv4`
- **Signature**: `def deregister_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DeregisterAccountResponse`
- **Returns (raw)**: `ApiResult[DeregisterAccountResponse, DeregisterAccountErrorBody]`
- **Error**: `DeregisterAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeregisterAccountResponse` | `amazon_audit_manager/models/deregister_account_response.py` |
| `DeregisterAccountErrorBody` | `amazon_audit_manager/errors/deregister_account_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.account.deregister_organization_admin_account

- **Route**: `POST /account/deregisterOrganizationAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def deregister_organization_admin_account(*, body: AccountDeregisterOrganizationAdminAccountRequest | AccountDeregisterOrganizationAdminAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeregisterOrganizationAdminAccountErrorBody]`
- **Error**: `DeregisterOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountDeregisterOrganizationAdminAccountRequest` | `amazon_audit_manager/models/account_deregister_organization_admin_account_request.py` |
| `AccountDeregisterOrganizationAdminAccountRequestDict` | `amazon_audit_manager/models/account_deregister_organization_admin_account_request.py` |
| `DeregisterOrganizationAdminAccountErrorBody` | `amazon_audit_manager/errors/deregister_organization_admin_account_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.account.get_account_status

- **Route**: `GET /account/status`
- **Auth**: `sigv4`
- **Signature**: `def get_account_status(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetAccountStatusResponse`
- **Returns (raw)**: `ApiResult[GetAccountStatusResponse, GetAccountStatusErrorBody]`
- **Error**: `GetAccountStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAccountStatusResponse` | `amazon_audit_manager/models/get_account_status_response.py` |
| `GetAccountStatusErrorBody` | `amazon_audit_manager/errors/get_account_status_error.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.account.get_organization_admin_account

- **Route**: `GET /account/organizationAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def get_organization_admin_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetOrganizationAdminAccountResponse`
- **Returns (raw)**: `ApiResult[GetOrganizationAdminAccountResponse, GetOrganizationAdminAccountErrorBody]`
- **Error**: `GetOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetOrganizationAdminAccountResponse` | `amazon_audit_manager/models/get_organization_admin_account_response.py` |
| `GetOrganizationAdminAccountErrorBody` | `amazon_audit_manager/errors/get_organization_admin_account_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.account.register_account

- **Route**: `POST /account/registerAccount`
- **Auth**: `sigv4`
- **Signature**: `def register_account(*, body: AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterAccountResponse`
- **Returns (raw)**: `ApiResult[RegisterAccountResponse, RegisterAccountErrorBody]`
- **Error**: `RegisterAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountRegisterAccountRequest` | `amazon_audit_manager/models/account_register_account_request.py` |
| `AccountRegisterAccountRequestDict` | `amazon_audit_manager/models/account_register_account_request.py` |
| `RegisterAccountResponse` | `amazon_audit_manager/models/register_account_response.py` |
| `RegisterAccountErrorBody` | `amazon_audit_manager/errors/register_account_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_audit_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

### client.account.register_organization_admin_account

- **Route**: `POST /account/registerOrganizationAdminAccount`
- **Auth**: `sigv4`
- **Signature**: `def register_organization_admin_account(*, body: AccountRegisterOrganizationAdminAccountRequest | AccountRegisterOrganizationAdminAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterOrganizationAdminAccountResponse`
- **Returns (raw)**: `ApiResult[RegisterOrganizationAdminAccountResponse, RegisterOrganizationAdminAccountErrorBody]`
- **Error**: `RegisterOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountRegisterOrganizationAdminAccountRequest` | `amazon_audit_manager/models/account_register_organization_admin_account_request.py` |
| `AccountRegisterOrganizationAdminAccountRequestDict` | `amazon_audit_manager/models/account_register_organization_admin_account_request.py` |
| `RegisterOrganizationAdminAccountResponse` | `amazon_audit_manager/models/register_organization_admin_account_response.py` |
| `RegisterOrganizationAdminAccountErrorBody` | `amazon_audit_manager/errors/register_organization_admin_account_error.py` |
| `ValidationException` | `amazon_audit_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_audit_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_audit_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_audit_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_audit_manager/models/internal_server_exception.py` |

