# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonAuditManagerClient](amazon_audit_manager/client.py)

## Account

> Source: [Account](amazon_audit_manager/apis/account.py)

<details>
<summary><code>def deregister_account(*, request_options: RequestOptionsOrDict | None = None) -> DeregisterAccountResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters an account in Audit Manager. Before you deregister, you can use the UpdateSettings API operation to set your preferred data retention policy. By default, Audit Manager retains your data. If you want to delete your data, you can use the DeregistrationPolicy attribute to request the deletion of your data. For more information about data retention, see Data Protection in the Audit Manager User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.account.deregister_account()
    # TODO: Handle 'response' of type DeregisterAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.account.deregister_account()
    # TODO: Handle 'response' of type DeregisterAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeregisterAccountResponse](amazon_audit_manager/models/deregister_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DeregisterAccountErrorBody](amazon_audit_manager/errors/deregister_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_organization_admin_account(*, body: AccountDeregisterOrganizationAdminAccountRequest | AccountDeregisterOrganizationAdminAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified Amazon Web Services account as a delegated administrator for Audit Manager. When you remove a delegated administrator from your Audit Manager settings, you continue to have access to the evidence that you previously collected under that account. This is also the case when you deregister a delegated administrator from Organizations. However, Audit Manager stops collecting and attaching evidence to that delegated administrator account moving forward. Keep in mind the following cleanup task if you use evidence finder: Before you use your management account to remove a delegated administrator, make sure that the current delegated administrator account signs in to Audit Manager and disables evidence finder first. Disabling evidence finder automatically deletes the event data store that was created in their account when they enabled evidence finder. If this task isn’t completed, the event data store remains in their account. In this case, we recommend that the original delegated administrator goes to CloudTrail Lake and manually deletes the event data store. This cleanup task is necessary to ensure that you don't end up with multiple event data stores. Audit Manager

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.account.deregister_organization_admin_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterOrganizationAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.account.deregister_organization_admin_account()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountDeregisterOrganizationAdminAccountRequest](amazon_audit_manager/models/account_deregister_organization_admin_account_request.py) \| [AccountDeregisterOrganizationAdminAccountRequestDict](amazon_audit_manager/models/account_deregister_organization_admin_account_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DeregisterOrganizationAdminAccountErrorBody](amazon_audit_manager/errors/deregister_organization_admin_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_status(*, request_options: RequestOptionsOrDict | None = None) -> GetAccountStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the registration status of an account in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.account.get_account_status()
    # TODO: Handle 'response' of type GetAccountStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.account.get_account_status()
    # TODO: Handle 'response' of type GetAccountStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetAccountStatusResponse](amazon_audit_manager/models/get_account_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetAccountStatusErrorBody](amazon_audit_manager/errors/get_account_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_organization_admin_account(*, request_options: RequestOptionsOrDict | None = None) -> GetOrganizationAdminAccountResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the name of the delegated Amazon Web Services administrator account for a specified organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.account.get_organization_admin_account()
    # TODO: Handle 'response' of type GetOrganizationAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOrganizationAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.account.get_organization_admin_account()
    # TODO: Handle 'response' of type GetOrganizationAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetOrganizationAdminAccountResponse](amazon_audit_manager/models/get_organization_admin_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetOrganizationAdminAccountErrorBody](amazon_audit_manager/errors/get_organization_admin_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_account(*, body: AccountRegisterAccountRequest | AccountRegisterAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterAccountResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables Audit Manager for the specified Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.account.register_account()
    # TODO: Handle 'response' of type RegisterAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.account.register_account()
    # TODO: Handle 'response' of type RegisterAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountRegisterAccountRequest](amazon_audit_manager/models/account_register_account_request.py) \| [AccountRegisterAccountRequestDict](amazon_audit_manager/models/account_register_account_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RegisterAccountResponse](amazon_audit_manager/models/register_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[RegisterAccountErrorBody](amazon_audit_manager/errors/register_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_audit_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_organization_admin_account(*, body: AccountRegisterOrganizationAdminAccountRequest | AccountRegisterOrganizationAdminAccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterOrganizationAdminAccountResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables an Amazon Web Services account within the organization as the delegated administrator for Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.account.register_organization_admin_account()
    # TODO: Handle 'response' of type RegisterOrganizationAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterOrganizationAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.account.register_organization_admin_account()
    # TODO: Handle 'response' of type RegisterOrganizationAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountRegisterOrganizationAdminAccountRequest](amazon_audit_manager/models/account_register_organization_admin_account_request.py) \| [AccountRegisterOrganizationAdminAccountRequestDict](amazon_audit_manager/models/account_register_organization_admin_account_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RegisterOrganizationAdminAccountResponse](amazon_audit_manager/models/register_organization_admin_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[RegisterOrganizationAdminAccountErrorBody](amazon_audit_manager/errors/register_organization_admin_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_audit_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Assessmentframeworksharerequests

> Source: [Assessmentframeworksharerequests](amazon_audit_manager/apis/assessmentframeworksharerequests.py)

<details>
<summary><code>def delete_assessment_framework_share(request_id: str, request_type: RequestTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a share request for a custom framework in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessmentframeworksharerequests.delete_assessment_framework_share(
        "some example string", RequestType.SENT
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentFrameworkShareErrorBody
```

**Async**

```python
try:
    response = await async_client.assessmentframeworksharerequests.delete_assessment_framework_share(
        "some example string", RequestType.SENT
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentFrameworkShareErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_id</code> | <code>str</code> | The unique identifier for the share request to be deleted. |
| <code>request_type</code> | <code>[RequestTypeOrStr](amazon_audit_manager/models/enums/request_type.py)</code> | Specifies whether the share request is a sent request or a received request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DeleteAssessmentFrameworkShareErrorBody](amazon_audit_manager/errors/delete_assessment_framework_share_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_framework_share_requests(request_type: RequestTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAssessmentFrameworkShareRequestsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of sent or received share requests for custom frameworks in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessmentframeworksharerequests.list_assessment_framework_share_requests(RequestType.SENT)
    # TODO: Handle 'response' of type ListAssessmentFrameworkShareRequestsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentFrameworkShareRequestsErrorBody
```

**Async**

```python
try:
    response = await async_client.assessmentframeworksharerequests.list_assessment_framework_share_requests(
        RequestType.SENT
    )
    # TODO: Handle 'response' of type ListAssessmentFrameworkShareRequestsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentFrameworkShareRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_type</code> | <code>[RequestTypeOrStr](amazon_audit_manager/models/enums/request_type.py)</code> | Specifies whether the share request is a sent request or a received request. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAssessmentFrameworkShareRequestsResponse](amazon_audit_manager/models/list_assessment_framework_share_requests_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListAssessmentFrameworkShareRequestsErrorBody](amazon_audit_manager/errors/list_assessment_framework_share_requests_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assessment_framework_share(request_id: str, *, body: AssessmentFrameworkShareRequestsRequest | AssessmentFrameworkShareRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAssessmentFrameworkShareResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a share request for a custom framework in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessmentframeworksharerequests.update_assessment_framework_share("some example string")
    # TODO: Handle 'response' of type UpdateAssessmentFrameworkShareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentFrameworkShareErrorBody
```

**Async**

```python
try:
    response = await async_client.assessmentframeworksharerequests.update_assessment_framework_share(
        "some example string"
    )
    # TODO: Handle 'response' of type UpdateAssessmentFrameworkShareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentFrameworkShareErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_id</code> | <code>str</code> | The unique identifier for the share request. |
| <code>body</code> | <code>[AssessmentFrameworkShareRequestsRequest](amazon_audit_manager/models/assessment_framework_share_requests_request.py) \| [AssessmentFrameworkShareRequestsRequestDict](amazon_audit_manager/models/assessment_framework_share_requests_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAssessmentFrameworkShareResponse](amazon_audit_manager/models/update_assessment_framework_share_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateAssessmentFrameworkShareErrorBody](amazon_audit_manager/errors/update_assessment_framework_share_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_audit_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Assessments

> Source: [Assessments](amazon_audit_manager/apis/assessments.py)

<details>
<summary><code>def create_assessment(*, body: AssessmentsRequest | AssessmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessments.create_assessment()
    # TODO: Handle 'response' of type CreateAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.assessments.create_assessment()
    # TODO: Handle 'response' of type CreateAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AssessmentsRequest](amazon_audit_manager/models/assessments_request.py) \| [AssessmentsRequestDict](amazon_audit_manager/models/assessments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateAssessmentResponse](amazon_audit_manager/models/create_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[CreateAssessmentErrorBody](amazon_audit_manager/errors/create_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_audit_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_audit_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_assessment(assessment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessments.delete_assessment("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.assessments.delete_assessment("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DeleteAssessmentErrorBody](amazon_audit_manager/errors/delete_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_assessment(assessment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specified assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessments.get_assessment("some example string")
    # TODO: Handle 'response' of type GetAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.assessments.get_assessment("some example string")
    # TODO: Handle 'response' of type GetAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetAssessmentResponse](amazon_audit_manager/models/get_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetAssessmentErrorBody](amazon_audit_manager/errors/get_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessments(*, status: StatusListAssessmentsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAssessmentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of current and past assessments from Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessments.list_assessments()
    # TODO: Handle 'response' of type ListAssessmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.assessments.list_assessments()
    # TODO: Handle 'response' of type ListAssessmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>[StatusListAssessmentsOrStr](amazon_audit_manager/models/enums/status_list_assessments.py) \| None</code> | The current status of the assessment.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAssessmentsResponse](amazon_audit_manager/models/list_assessments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListAssessmentsErrorBody](amazon_audit_manager/errors/list_assessments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assessment(assessment_id: str, *, body: AssessmentsRequestUpdateAssessment | AssessmentsRequestUpdateAssessmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Edits an Audit Manager assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessments.update_assessment("some example string")
    # TODO: Handle 'response' of type UpdateAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.assessments.update_assessment("some example string")
    # TODO: Handle 'response' of type UpdateAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsRequestUpdateAssessment](amazon_audit_manager/models/assessments_request_update_assessment.py) \| [AssessmentsRequestUpdateAssessmentDict](amazon_audit_manager/models/assessments_request_update_assessment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAssessmentResponse](amazon_audit_manager/models/update_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateAssessmentErrorBody](amazon_audit_manager/errors/update_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_audit_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_audit_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assessment_status(assessment_id: str, *, body: AssessmentsStatusRequest | AssessmentsStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAssessmentStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of an assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.assessments.update_assessment_status("some example string")
    # TODO: Handle 'response' of type UpdateAssessmentStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.assessments.update_assessment_status("some example string")
    # TODO: Handle 'response' of type UpdateAssessmentStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsStatusRequest](amazon_audit_manager/models/assessments_status_request.py) \| [AssessmentsStatusRequestDict](amazon_audit_manager/models/assessments_status_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAssessmentStatusResponse](amazon_audit_manager/models/update_assessment_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateAssessmentStatusErrorBody](amazon_audit_manager/errors/update_assessment_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_audit_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Controls

> Source: [Controls](amazon_audit_manager/apis/controls.py)

<details>
<summary><code>def create_control(*, body: ControlsRequest | ControlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateControlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new custom control in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.create_control()
    # TODO: Handle 'response' of type CreateControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.create_control()
    # TODO: Handle 'response' of type CreateControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ControlsRequest](amazon_audit_manager/models/controls_request.py) \| [ControlsRequestDict](amazon_audit_manager/models/controls_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateControlResponse](amazon_audit_manager/models/create_control_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[CreateControlErrorBody](amazon_audit_manager/errors/create_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_audit_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_control(control_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a custom control in Audit Manager. When you invoke this operation, the custom control is deleted from any frameworks or assessments that it’s currently part of. As a result, Audit Manager will stop collecting evidence for that custom control in all of your assessments. This includes assessments that you previously created before you deleted the custom control.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.delete_control("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.delete_control("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>control_id</code> | <code>str</code> | The unique identifier for the control. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DeleteControlErrorBody](amazon_audit_manager/errors/delete_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_control(control_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetControlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specified control.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.get_control("some example string")
    # TODO: Handle 'response' of type GetControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.get_control("some example string")
    # TODO: Handle 'response' of type GetControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>control_id</code> | <code>str</code> | The identifier for the control. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetControlResponse](amazon_audit_manager/models/get_control_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetControlErrorBody](amazon_audit_manager/errors/get_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_controls(control_type: ControlTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, control_catalog_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListControlsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of controls from Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.list_controls(ControlType.STANDARD)
    # TODO: Handle 'response' of type ListControlsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlsErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.list_controls(ControlType.STANDARD)
    # TODO: Handle 'response' of type ListControlsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>control_type</code> | <code>[ControlTypeOrStr](amazon_audit_manager/models/enums/control_type.py)</code> | A filter that narrows the list of controls to a specific type. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>control_catalog_id</code> | <code>str \| None</code> | A filter that narrows the list of controls to a specific resource from the Amazon Web Services Control Catalog. To use this parameter, specify the ARN of the Control Catalog resource. You can specify either a control domain, a control objective, or a common control. For information about how to find the ARNs for these resources, see ListDomains , ListObjectives , and ListCommonControls . You can only filter by one Control Catalog resource at a time. Specifying multiple resource ARNs isn’t currently supported. If you want to filter by more than one ARN, we recommend that you run the ListControl<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListControlsResponse](amazon_audit_manager/models/list_controls_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListControlsErrorBody](amazon_audit_manager/errors/list_controls_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assessment_control(assessment_id: str, control_set_id: str, control_id: str, *, body: AssessmentsControlSetsControlsControlIdRequest | AssessmentsControlSetsControlsControlIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAssessmentControlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a control within an assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.update_assessment_control(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.update_assessment_control(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The unique identifier for the control set. |
| <code>control_id</code> | <code>str</code> | The unique identifier for the control. |
| <code>body</code> | <code>[AssessmentsControlSetsControlsControlIdRequest](amazon_audit_manager/models/assessments_control_sets_controls_control_id_request.py) \| [AssessmentsControlSetsControlsControlIdRequestDict](amazon_audit_manager/models/assessments_control_sets_controls_control_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAssessmentControlResponse](amazon_audit_manager/models/update_assessment_control_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateAssessmentControlErrorBody](amazon_audit_manager/errors/update_assessment_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_control(control_id: str, *, body: ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateControlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a custom control in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.controls.update_control("some example string")
    # TODO: Handle 'response' of type UpdateControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateControlErrorBody
```

**Async**

```python
try:
    response = await async_client.controls.update_control("some example string")
    # TODO: Handle 'response' of type UpdateControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>control_id</code> | <code>str</code> | The identifier for the control. |
| <code>body</code> | <code>[ControlsRequestUpdateControl](amazon_audit_manager/models/controls_request_update_control.py) \| [ControlsRequestUpdateControlDict](amazon_audit_manager/models/controls_request_update_control.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateControlResponse](amazon_audit_manager/models/update_control_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateControlErrorBody](amazon_audit_manager/errors/update_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Delegations

> Source: [Delegations](amazon_audit_manager/apis/delegations.py)

<details>
<summary><code>def batch_create_delegation_by_assessment(assessment_id: str, *, body: AssessmentsDelegationsRequest | AssessmentsDelegationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchCreateDelegationByAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a batch of delegations for an assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.delegations.batch_create_delegation_by_assessment("some example string")
    # TODO: Handle 'response' of type BatchCreateDelegationByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchCreateDelegationByAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.delegations.batch_create_delegation_by_assessment("some example string")
    # TODO: Handle 'response' of type BatchCreateDelegationByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchCreateDelegationByAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsDelegationsRequest](amazon_audit_manager/models/assessments_delegations_request.py) \| [AssessmentsDelegationsRequestDict](amazon_audit_manager/models/assessments_delegations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchCreateDelegationByAssessmentResponse](amazon_audit_manager/models/batch_create_delegation_by_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[BatchCreateDelegationByAssessmentErrorBody](amazon_audit_manager/errors/batch_create_delegation_by_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_delegation_by_assessment(assessment_id: str, *, body: AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment | AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchDeleteDelegationByAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a batch of delegations for an assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.delegations.batch_delete_delegation_by_assessment("some example string")
    # TODO: Handle 'response' of type BatchDeleteDelegationByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDeleteDelegationByAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.delegations.batch_delete_delegation_by_assessment("some example string")
    # TODO: Handle 'response' of type BatchDeleteDelegationByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDeleteDelegationByAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsDelegationsRequestBatchDeleteDelegationByAssessment](amazon_audit_manager/models/assessments_delegations_request_batch_delete_delegation_by_assessment.py) \| [AssessmentsDelegationsRequestBatchDeleteDelegationByAssessmentDict](amazon_audit_manager/models/assessments_delegations_request_batch_delete_delegation_by_assessment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchDeleteDelegationByAssessmentResponse](amazon_audit_manager/models/batch_delete_delegation_by_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[BatchDeleteDelegationByAssessmentErrorBody](amazon_audit_manager/errors/batch_delete_delegation_by_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delegations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetDelegationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of delegations from an audit owner to a delegate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.delegations.get_delegations()
    # TODO: Handle 'response' of type GetDelegationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDelegationsErrorBody
```

**Async**

```python
try:
    response = await async_client.delegations.get_delegations()
    # TODO: Handle 'response' of type GetDelegationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDelegationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetDelegationsResponse](amazon_audit_manager/models/get_delegations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetDelegationsErrorBody](amazon_audit_manager/errors/get_delegations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EvidenceApi

> Source: [EvidenceApi](amazon_audit_manager/apis/evidence_api.py)

<details>
<summary><code>def batch_import_evidence_to_assessment_control(assessment_id: str, control_set_id: str, control_id: str, *, body: AssessmentsControlSetsControlsControlIdEvidenceRequest | AssessmentsControlSetsControlsControlIdEvidenceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchImportEvidenceToAssessmentControlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more pieces of evidence to a control in an Audit Manager assessment. You can import manual evidence from any S3 bucket by specifying the S3 URI of the object. You can also upload a file from your browser, or enter plain text in response to a risk assessment question. The following restrictions apply to this action: manualEvidence can be only one of the following: evidenceFileName, s3ResourcePath, or textResponse Maximum size of an individual evidence file: 100 MB Number of daily manual evidence uploads per control: 100 Supported file formats: See Supported file types for manual evidence in the Audit Manager User Guide For more information about Audit Manager service restrictions, see Quotas and restrictions for Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.evidence_api.batch_import_evidence_to_assessment_control(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type BatchImportEvidenceToAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchImportEvidenceToAssessmentControlErrorBody
```

**Async**

```python
try:
    response = await async_client.evidence_api.batch_import_evidence_to_assessment_control(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type BatchImportEvidenceToAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchImportEvidenceToAssessmentControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The identifier for the control set. |
| <code>control_id</code> | <code>str</code> | The identifier for the control. |
| <code>body</code> | <code>[AssessmentsControlSetsControlsControlIdEvidenceRequest](amazon_audit_manager/models/assessments_control_sets_controls_control_id_evidence_request.py) \| [AssessmentsControlSetsControlsControlIdEvidenceRequestDict](amazon_audit_manager/models/assessments_control_sets_controls_control_id_evidence_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchImportEvidenceToAssessmentControlResponse](amazon_audit_manager/models/batch_import_evidence_to_assessment_control_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[BatchImportEvidenceToAssessmentControlErrorBody](amazon_audit_manager/errors/batch_import_evidence_to_assessment_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_audit_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_evidence(assessment_id: str, control_set_id: str, evidence_folder_id: str, evidence_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetEvidenceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specified evidence item.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.evidence_api.get_evidence(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceErrorBody
```

**Async**

```python
try:
    response = await async_client.evidence_api.get_evidence(
        "some example string", "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The unique identifier for the control set. |
| <code>evidence_folder_id</code> | <code>str</code> | The unique identifier for the folder that the evidence is stored in. |
| <code>evidence_id</code> | <code>str</code> | The unique identifier for the evidence. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEvidenceResponse](amazon_audit_manager/models/get_evidence_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetEvidenceErrorBody](amazon_audit_manager/errors/get_evidence_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_evidence_by_evidence_folder(assessment_id: str, control_set_id: str, evidence_folder_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetEvidenceByEvidenceFolderResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all evidence from a specified evidence folder in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.evidence_api.get_evidence_by_evidence_folder(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceByEvidenceFolderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceByEvidenceFolderErrorBody
```

**Async**

```python
try:
    response = await async_client.evidence_api.get_evidence_by_evidence_folder(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceByEvidenceFolderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceByEvidenceFolderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The identifier for the control set. |
| <code>evidence_folder_id</code> | <code>str</code> | The unique identifier for the folder that the evidence is stored in. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEvidenceByEvidenceFolderResponse](amazon_audit_manager/models/get_evidence_by_evidence_folder_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetEvidenceByEvidenceFolderErrorBody](amazon_audit_manager/errors/get_evidence_by_evidence_folder_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_evidence_folders_by_assessment_control(assessment_id: str, control_set_id: str, control_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetEvidenceFoldersByAssessmentControlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.evidence_api.get_evidence_folders_by_assessment_control(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceFoldersByAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFoldersByAssessmentControlErrorBody
```

**Async**

```python
try:
    response = await async_client.evidence_api.get_evidence_folders_by_assessment_control(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceFoldersByAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFoldersByAssessmentControlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The identifier for the control set. |
| <code>control_id</code> | <code>str</code> | The identifier for the control. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEvidenceFoldersByAssessmentControlResponse](amazon_audit_manager/models/get_evidence_folders_by_assessment_control_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetEvidenceFoldersByAssessmentControlErrorBody](amazon_audit_manager/errors/get_evidence_folders_by_assessment_control_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Frameworks

> Source: [Frameworks](amazon_audit_manager/apis/frameworks.py)

<details>
<summary><code>def create_assessment_framework(*, body: AssessmentFrameworksRequest | AssessmentFrameworksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAssessmentFrameworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a custom framework in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.frameworks.create_assessment_framework()
    # TODO: Handle 'response' of type CreateAssessmentFrameworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentFrameworkErrorBody
```

**Async**

```python
try:
    response = await async_client.frameworks.create_assessment_framework()
    # TODO: Handle 'response' of type CreateAssessmentFrameworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentFrameworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AssessmentFrameworksRequest](amazon_audit_manager/models/assessment_frameworks_request.py) \| [AssessmentFrameworksRequestDict](amazon_audit_manager/models/assessment_frameworks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateAssessmentFrameworkResponse](amazon_audit_manager/models/create_assessment_framework_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[CreateAssessmentFrameworkErrorBody](amazon_audit_manager/errors/create_assessment_framework_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_audit_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_assessment_framework(framework_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a custom framework in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.frameworks.delete_assessment_framework("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentFrameworkErrorBody
```

**Async**

```python
try:
    response = await async_client.frameworks.delete_assessment_framework("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentFrameworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>framework_id</code> | <code>str</code> | The identifier for the custom framework. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DeleteAssessmentFrameworkErrorBody](amazon_audit_manager/errors/delete_assessment_framework_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_assessment_framework(framework_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAssessmentFrameworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specified framework.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.frameworks.get_assessment_framework("some example string")
    # TODO: Handle 'response' of type GetAssessmentFrameworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentFrameworkErrorBody
```

**Async**

```python
try:
    response = await async_client.frameworks.get_assessment_framework("some example string")
    # TODO: Handle 'response' of type GetAssessmentFrameworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentFrameworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>framework_id</code> | <code>str</code> | The identifier for the framework. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetAssessmentFrameworkResponse](amazon_audit_manager/models/get_assessment_framework_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetAssessmentFrameworkErrorBody](amazon_audit_manager/errors/get_assessment_framework_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_frameworks(framework_type: FrameworkTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAssessmentFrameworksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the frameworks that are available in the Audit Manager framework library.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.frameworks.list_assessment_frameworks(FrameworkType.STANDARD)
    # TODO: Handle 'response' of type ListAssessmentFrameworksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentFrameworksErrorBody
```

**Async**

```python
try:
    response = await async_client.frameworks.list_assessment_frameworks(FrameworkType.STANDARD)
    # TODO: Handle 'response' of type ListAssessmentFrameworksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentFrameworksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>framework_type</code> | <code>[FrameworkTypeOrStr](amazon_audit_manager/models/enums/framework_type.py)</code> | The type of framework, such as a standard framework or a custom framework. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAssessmentFrameworksResponse](amazon_audit_manager/models/list_assessment_frameworks_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListAssessmentFrameworksErrorBody](amazon_audit_manager/errors/list_assessment_frameworks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assessment_framework(framework_id: str, *, body: AssessmentFrameworksRequestUpdateAssessmentFramework | AssessmentFrameworksRequestUpdateAssessmentFrameworkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAssessmentFrameworkResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a custom framework in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.frameworks.update_assessment_framework("some example string")
    # TODO: Handle 'response' of type UpdateAssessmentFrameworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentFrameworkErrorBody
```

**Async**

```python
try:
    response = await async_client.frameworks.update_assessment_framework("some example string")
    # TODO: Handle 'response' of type UpdateAssessmentFrameworkResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentFrameworkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>framework_id</code> | <code>str</code> | The unique identifier for the framework. |
| <code>body</code> | <code>[AssessmentFrameworksRequestUpdateAssessmentFramework](amazon_audit_manager/models/assessment_frameworks_request_update_assessment_framework.py) \| [AssessmentFrameworksRequestUpdateAssessmentFrameworkDict](amazon_audit_manager/models/assessment_frameworks_request_update_assessment_framework.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAssessmentFrameworkResponse](amazon_audit_manager/models/update_assessment_framework_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateAssessmentFrameworkErrorBody](amazon_audit_manager/errors/update_assessment_framework_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_audit_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InsightsApi

> Source: [InsightsApi](amazon_audit_manager/apis/insights_api.py)

<details>
<summary><code>def get_insights(*, request_options: RequestOptionsOrDict | None = None) -> GetInsightsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the latest analytics data for all your current active assessments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insights_api.get_insights()
    # TODO: Handle 'response' of type GetInsightsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInsightsErrorBody
```

**Async**

```python
try:
    response = await async_client.insights_api.get_insights()
    # TODO: Handle 'response' of type GetInsightsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInsightsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetInsightsResponse](amazon_audit_manager/models/get_insights_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetInsightsErrorBody](amazon_audit_manager/errors/get_insights_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_insights_by_assessment(assessment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetInsightsByAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the latest analytics data for a specific active assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insights_api.get_insights_by_assessment("some example string")
    # TODO: Handle 'response' of type GetInsightsByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInsightsByAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.insights_api.get_insights_by_assessment("some example string")
    # TODO: Handle 'response' of type GetInsightsByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInsightsByAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetInsightsByAssessmentResponse](amazon_audit_manager/models/get_insights_by_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetInsightsByAssessmentErrorBody](amazon_audit_manager/errors/get_insights_by_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_control_insights_by_control_domain(control_domain_id: str, assessment_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAssessmentControlInsightsByControlDomainResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the latest analytics data for controls within a specific control domain and a specific active assessment. Control insights are listed only if the control belongs to the control domain and assessment that was specified. Moreover, the control must have collected evidence on the lastUpdated date of controlInsightsByAssessment. If neither of these conditions are met, no data is listed for that control.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insights_api.list_assessment_control_insights_by_control_domain(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListAssessmentControlInsightsByControlDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentControlInsightsByControlDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.insights_api.list_assessment_control_insights_by_control_domain(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type ListAssessmentControlInsightsByControlDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentControlInsightsByControlDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>control_domain_id</code> | <code>str</code> | The unique identifier for the control domain. Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the active assessment. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAssessmentControlInsightsByControlDomainResponse](amazon_audit_manager/models/list_assessment_control_insights_by_control_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListAssessmentControlInsightsByControlDomainErrorBody](amazon_audit_manager/errors/list_assessment_control_insights_by_control_domain_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_control_domain_insights(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListControlDomainInsightsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the latest analytics data for control domains across all of your active assessments. Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. A control domain is listed only if at least one of the controls within that domain collected evidence on the lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that control domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insights_api.list_control_domain_insights()
    # TODO: Handle 'response' of type ListControlDomainInsightsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlDomainInsightsErrorBody
```

**Async**

```python
try:
    response = await async_client.insights_api.list_control_domain_insights()
    # TODO: Handle 'response' of type ListControlDomainInsightsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlDomainInsightsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListControlDomainInsightsResponse](amazon_audit_manager/models/list_control_domain_insights_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListControlDomainInsightsErrorBody](amazon_audit_manager/errors/list_control_domain_insights_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_control_domain_insights_by_assessment(assessment_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListControlDomainInsightsByAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists analytics data for control domains within a specified active assessment. Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. A control domain is listed only if at least one of the controls within that domain collected evidence on the lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insights_api.list_control_domain_insights_by_assessment("some example string")
    # TODO: Handle 'response' of type ListControlDomainInsightsByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlDomainInsightsByAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.insights_api.list_control_domain_insights_by_assessment("some example string")
    # TODO: Handle 'response' of type ListControlDomainInsightsByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlDomainInsightsByAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the active assessment. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListControlDomainInsightsByAssessmentResponse](amazon_audit_manager/models/list_control_domain_insights_by_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListControlDomainInsightsByAssessmentErrorBody](amazon_audit_manager/errors/list_control_domain_insights_by_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_control_insights_by_control_domain(control_domain_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListControlInsightsByControlDomainResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the latest analytics data for controls within a specific control domain across all active assessments. Control insights are listed only if the control belongs to the control domain that was specified and the control collected evidence on the lastUpdated date of controlInsightsMetadata. If neither of these conditions are met, no data is listed for that control.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.insights_api.list_control_insights_by_control_domain("some example string")
    # TODO: Handle 'response' of type ListControlInsightsByControlDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlInsightsByControlDomainErrorBody
```

**Async**

```python
try:
    response = await async_client.insights_api.list_control_insights_by_control_domain("some example string")
    # TODO: Handle 'response' of type ListControlInsightsByControlDomainResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListControlInsightsByControlDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>control_domain_id</code> | <code>str</code> | The unique identifier for the control domain. Audit Manager supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListControlInsightsByControlDomainResponse](amazon_audit_manager/models/list_control_insights_by_control_domain_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListControlInsightsByControlDomainErrorBody](amazon_audit_manager/errors/list_control_insights_by_control_domain_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_audit_manager/apis/operations.py)

<details>
<summary><code>def associate_assessment_report_evidence_folder(assessment_id: str, *, body: AssessmentsAssociateToAssessmentReportRequest | AssessmentsAssociateToAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates an evidence folder to an assessment report in an Audit Manager assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.associate_assessment_report_evidence_folder("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateAssessmentReportEvidenceFolderErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.associate_assessment_report_evidence_folder("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateAssessmentReportEvidenceFolderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsAssociateToAssessmentReportRequest](amazon_audit_manager/models/assessments_associate_to_assessment_report_request.py) \| [AssessmentsAssociateToAssessmentReportRequestDict](amazon_audit_manager/models/assessments_associate_to_assessment_report_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[AssociateAssessmentReportEvidenceFolderErrorBody](amazon_audit_manager/errors/associate_assessment_report_evidence_folder_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_associate_assessment_report_evidence(assessment_id: str, *, body: AssessmentsBatchAssociateToAssessmentReportRequest | AssessmentsBatchAssociateToAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchAssociateAssessmentReportEvidenceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a list of evidence to an assessment report in an Audit Manager assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_associate_assessment_report_evidence("some example string")
    # TODO: Handle 'response' of type BatchAssociateAssessmentReportEvidenceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAssociateAssessmentReportEvidenceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_associate_assessment_report_evidence("some example string")
    # TODO: Handle 'response' of type BatchAssociateAssessmentReportEvidenceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAssociateAssessmentReportEvidenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsBatchAssociateToAssessmentReportRequest](amazon_audit_manager/models/assessments_batch_associate_to_assessment_report_request.py) \| [AssessmentsBatchAssociateToAssessmentReportRequestDict](amazon_audit_manager/models/assessments_batch_associate_to_assessment_report_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchAssociateAssessmentReportEvidenceResponse](amazon_audit_manager/models/batch_associate_assessment_report_evidence_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[BatchAssociateAssessmentReportEvidenceErrorBody](amazon_audit_manager/errors/batch_associate_assessment_report_evidence_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_disassociate_assessment_report_evidence(assessment_id: str, *, body: AssessmentsBatchDisassociateFromAssessmentReportRequest | AssessmentsBatchDisassociateFromAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchDisassociateAssessmentReportEvidenceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a list of evidence from an assessment report in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_disassociate_assessment_report_evidence("some example string")
    # TODO: Handle 'response' of type BatchDisassociateAssessmentReportEvidenceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDisassociateAssessmentReportEvidenceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_disassociate_assessment_report_evidence("some example string")
    # TODO: Handle 'response' of type BatchDisassociateAssessmentReportEvidenceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDisassociateAssessmentReportEvidenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsBatchDisassociateFromAssessmentReportRequest](amazon_audit_manager/models/assessments_batch_disassociate_from_assessment_report_request.py) \| [AssessmentsBatchDisassociateFromAssessmentReportRequestDict](amazon_audit_manager/models/assessments_batch_disassociate_from_assessment_report_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchDisassociateAssessmentReportEvidenceResponse](amazon_audit_manager/models/batch_disassociate_assessment_report_evidence_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[BatchDisassociateAssessmentReportEvidenceErrorBody](amazon_audit_manager/errors/batch_disassociate_assessment_report_evidence_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_assessment_report_evidence_folder(assessment_id: str, *, body: AssessmentsDisassociateFromAssessmentReportRequest | AssessmentsDisassociateFromAssessmentReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates an evidence folder from the specified assessment report in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.disassociate_assessment_report_evidence_folder("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateAssessmentReportEvidenceFolderErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.disassociate_assessment_report_evidence_folder("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateAssessmentReportEvidenceFolderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsDisassociateFromAssessmentReportRequest](amazon_audit_manager/models/assessments_disassociate_from_assessment_report_request.py) \| [AssessmentsDisassociateFromAssessmentReportRequestDict](amazon_audit_manager/models/assessments_disassociate_from_assessment_report_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DisassociateAssessmentReportEvidenceFolderErrorBody](amazon_audit_manager/errors/disassociate_assessment_report_evidence_folder_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_assessment_report_url(assessment_report_id: str, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAssessmentReportUrlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the URL of an assessment report in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_assessment_report_url("some example string", "some example string")
    # TODO: Handle 'response' of type GetAssessmentReportUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentReportUrlErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_assessment_report_url("some example string", "some example string")
    # TODO: Handle 'response' of type GetAssessmentReportUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentReportUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_report_id</code> | <code>str</code> | The unique identifier for the assessment report. |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetAssessmentReportUrlResponse](amazon_audit_manager/models/get_assessment_report_url_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetAssessmentReportUrlErrorBody](amazon_audit_manager/errors/get_assessment_report_url_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_change_logs(assessment_id: str, *, control_set_id: str | None = None, control_id: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetChangeLogsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of changelogs from Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_change_logs("some example string")
    # TODO: Handle 'response' of type GetChangeLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChangeLogsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_change_logs("some example string")
    # TODO: Handle 'response' of type GetChangeLogsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChangeLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>control_set_id</code> | <code>str \| None</code> | The unique identifier for the control set.<br>**Default**: <code>None</code> |
| <code>control_id</code> | <code>str \| None</code> | The unique identifier for the control.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetChangeLogsResponse](amazon_audit_manager/models/get_change_logs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetChangeLogsErrorBody](amazon_audit_manager/errors/get_change_logs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_evidence_file_upload_url(file_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetEvidenceFileUploadUrlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a presigned Amazon S3 URL that can be used to upload a file as manual evidence. For instructions on how to use this operation, see Upload a file from your browser in the Audit Manager User Guide. The following restrictions apply to this operation: Maximum size of an individual evidence file: 100 MB Number of daily manual evidence uploads per control: 100 Supported file formats: See Supported file types for manual evidence in the Audit Manager User Guide For more information about Audit Manager service restrictions, see Quotas and restrictions for Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_evidence_file_upload_url("some example string")
    # TODO: Handle 'response' of type GetEvidenceFileUploadUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFileUploadUrlErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_evidence_file_upload_url("some example string")
    # TODO: Handle 'response' of type GetEvidenceFileUploadUrlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFileUploadUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_name</code> | <code>str</code> | The file that you want to upload. For a list of supported file formats, see Supported file types for manual evidence in the Audit Manager User Guide. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEvidenceFileUploadUrlResponse](amazon_audit_manager/models/get_evidence_file_upload_url_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetEvidenceFileUploadUrlErrorBody](amazon_audit_manager/errors/get_evidence_file_upload_url_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_audit_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_evidence_folder(assessment_id: str, control_set_id: str, evidence_folder_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetEvidenceFolderResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an evidence folder from a specified assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_evidence_folder(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceFolderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFolderErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_evidence_folder(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceFolderResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFolderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The unique identifier for the control set. |
| <code>evidence_folder_id</code> | <code>str</code> | The unique identifier for the folder that the evidence is stored in. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEvidenceFolderResponse](amazon_audit_manager/models/get_evidence_folder_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetEvidenceFolderErrorBody](amazon_audit_manager/errors/get_evidence_folder_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_evidence_folders_by_assessment(assessment_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetEvidenceFoldersByAssessmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the evidence folders from a specified assessment in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_evidence_folders_by_assessment("some example string")
    # TODO: Handle 'response' of type GetEvidenceFoldersByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFoldersByAssessmentErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_evidence_folders_by_assessment("some example string")
    # TODO: Handle 'response' of type GetEvidenceFoldersByAssessmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFoldersByAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEvidenceFoldersByAssessmentResponse](amazon_audit_manager/models/get_evidence_folders_by_assessment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetEvidenceFoldersByAssessmentErrorBody](amazon_audit_manager/errors/get_evidence_folders_by_assessment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_evidence_folders_by_assessment_control2(assessment_id: str, control_set_id: str, control_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetEvidenceFoldersByAssessmentControlResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_evidence_folders_by_assessment_control2(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceFoldersByAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFoldersByAssessmentControl2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_evidence_folders_by_assessment_control2(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetEvidenceFoldersByAssessmentControlResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEvidenceFoldersByAssessmentControl2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The identifier for the control set. |
| <code>control_id</code> | <code>str</code> | The identifier for the control. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetEvidenceFoldersByAssessmentControlResponse](amazon_audit_manager/models/get_evidence_folders_by_assessment_control_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetEvidenceFoldersByAssessmentControl2ErrorBody](amazon_audit_manager/errors/get_evidence_folders_by_assessment_control2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_services_in_scope(*, request_options: RequestOptionsOrDict | None = None) -> GetServicesInScopeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the Amazon Web Services services from which Audit Manager can collect evidence. Audit Manager defines which Amazon Web Services services are in scope for an assessment. Audit Manager infers this scope by examining the assessment’s controls and their data sources, and then mapping this information to one or more of the corresponding Amazon Web Services services that are in this list. For information about why it's no longer possible to specify services in scope manually, see I can't edit the services in scope for my assessment in the Troubleshooting section of the Audit Manager user guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_services_in_scope()
    # TODO: Handle 'response' of type GetServicesInScopeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServicesInScopeErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_services_in_scope()
    # TODO: Handle 'response' of type GetServicesInScopeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetServicesInScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetServicesInScopeResponse](amazon_audit_manager/models/get_services_in_scope_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetServicesInScopeErrorBody](amazon_audit_manager/errors/get_services_in_scope_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_keywords_for_data_source(source: SourceOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListKeywordsForDataSourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of keywords that are pre-mapped to the specified control data source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_keywords_for_data_source(Source.AWS_CLOUDTRAIL)
    # TODO: Handle 'response' of type ListKeywordsForDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListKeywordsForDataSourceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_keywords_for_data_source(Source.AWS_CLOUDTRAIL)
    # TODO: Handle 'response' of type ListKeywordsForDataSourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListKeywordsForDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>source</code> | <code>[SourceOrStr](amazon_audit_manager/models/enums/source.py)</code> | The control mapping data source that the keywords apply to. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListKeywordsForDataSourceResponse](amazon_audit_manager/models/list_keywords_for_data_source_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListKeywordsForDataSourceErrorBody](amazon_audit_manager/errors/list_keywords_for_data_source_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_notifications(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNotificationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all Audit Manager notifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_notifications()
    # TODO: Handle 'response' of type ListNotificationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotificationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_notifications()
    # TODO: Handle 'response' of type ListNotificationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNotificationsResponse](amazon_audit_manager/models/list_notifications_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListNotificationsErrorBody](amazon_audit_manager/errors/list_notifications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_assessment_framework_share(framework_id: str, *, body: AssessmentFrameworksShareRequestsRequest | AssessmentFrameworksShareRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartAssessmentFrameworkShareResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a share request for a custom framework in Audit Manager. The share request specifies a recipient and notifies them that a custom framework is available. Recipients have 120 days to accept or decline the request. If no action is taken, the share request expires. When you create a share request, Audit Manager stores a snapshot of your custom framework in the US East (N. Virginia) Amazon Web Services Region. Audit Manager also stores a backup of the same snapshot in the US West (Oregon) Amazon Web Services Region. Audit Manager deletes the snapshot and the backup snapshot when one of the following events occurs: The sender revokes the share request. The recipient declines the share request. The recipient encounters an error and doesn't successfully accept the share request. The share request expires before the recipient responds to the request. When a sender resends a share request, the snapshot is replaced with an updated version that corresponds with the latest version of the custom framework. When a recipient accepts a share request, the snapshot is replicated into their Amazon Web Services account under the Amazon Web Services Region that was specified in the share request

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_assessment_framework_share("some example string")
    # TODO: Handle 'response' of type StartAssessmentFrameworkShareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartAssessmentFrameworkShareErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_assessment_framework_share("some example string")
    # TODO: Handle 'response' of type StartAssessmentFrameworkShareResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartAssessmentFrameworkShareErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>framework_id</code> | <code>str</code> | The unique identifier for the custom framework to be shared. |
| <code>body</code> | <code>[AssessmentFrameworksShareRequestsRequest](amazon_audit_manager/models/assessment_frameworks_share_requests_request.py) \| [AssessmentFrameworksShareRequestsRequestDict](amazon_audit_manager/models/assessment_frameworks_share_requests_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartAssessmentFrameworkShareResponse](amazon_audit_manager/models/start_assessment_framework_share_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[StartAssessmentFrameworkShareErrorBody](amazon_audit_manager/errors/start_assessment_framework_share_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assessment_control_set_status(assessment_id: str, control_set_id: str, *, body: AssessmentsControlSetsStatusRequest | AssessmentsControlSetsStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAssessmentControlSetStatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of a control set in an Audit Manager assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_assessment_control_set_status("some example string", "some example string")
    # TODO: Handle 'response' of type UpdateAssessmentControlSetStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentControlSetStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_assessment_control_set_status(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type UpdateAssessmentControlSetStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentControlSetStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>control_set_id</code> | <code>str</code> | The unique identifier for the control set. |
| <code>body</code> | <code>[AssessmentsControlSetsStatusRequest](amazon_audit_manager/models/assessments_control_sets_status_request.py) \| [AssessmentsControlSetsStatusRequestDict](amazon_audit_manager/models/assessments_control_sets_status_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateAssessmentControlSetStatusResponse](amazon_audit_manager/models/update_assessment_control_set_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateAssessmentControlSetStatusErrorBody](amazon_audit_manager/errors/update_assessment_control_set_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_assessment_report_integrity(*, body: AssessmentReportsIntegrityRequest | AssessmentReportsIntegrityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ValidateAssessmentReportIntegrityResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Validates the integrity of an assessment report in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.validate_assessment_report_integrity()
    # TODO: Handle 'response' of type ValidateAssessmentReportIntegrityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidateAssessmentReportIntegrityErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.validate_assessment_report_integrity()
    # TODO: Handle 'response' of type ValidateAssessmentReportIntegrityResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ValidateAssessmentReportIntegrityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AssessmentReportsIntegrityRequest](amazon_audit_manager/models/assessment_reports_integrity_request.py) \| [AssessmentReportsIntegrityRequestDict](amazon_audit_manager/models/assessment_reports_integrity_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ValidateAssessmentReportIntegrityResponse](amazon_audit_manager/models/validate_assessment_report_integrity_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ValidateAssessmentReportIntegrityErrorBody](amazon_audit_manager/errors/validate_assessment_report_integrity_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Reports

> Source: [Reports](amazon_audit_manager/apis/reports.py)

<details>
<summary><code>def create_assessment_report(assessment_id: str, *, body: AssessmentsReportsRequest | AssessmentsReportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAssessmentReportResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an assessment report for the specified assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.reports.create_assessment_report("some example string")
    # TODO: Handle 'response' of type CreateAssessmentReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentReportErrorBody
```

**Async**

```python
try:
    response = await async_client.reports.create_assessment_report("some example string")
    # TODO: Handle 'response' of type CreateAssessmentReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The identifier for the assessment. |
| <code>body</code> | <code>[AssessmentsReportsRequest](amazon_audit_manager/models/assessments_reports_request.py) \| [AssessmentsReportsRequestDict](amazon_audit_manager/models/assessments_reports_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateAssessmentReportResponse](amazon_audit_manager/models/create_assessment_report_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[CreateAssessmentReportErrorBody](amazon_audit_manager/errors/create_assessment_report_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_assessment_report(assessment_id: str, assessment_report_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an assessment report in Audit Manager. When you run the DeleteAssessmentReport operation, Audit Manager attempts to delete the following data: The specified assessment report that’s stored in your S3 bucket The associated metadata that’s stored in Audit Manager If Audit Manager can’t access the assessment report in your S3 bucket, the report isn’t deleted. In this event, the DeleteAssessmentReport operation doesn’t fail. Instead, it proceeds to delete the associated metadata only. You must then delete the assessment report from the S3 bucket yourself. This scenario happens when Audit Manager receives a 403 (Forbidden) or 404 (Not Found) error from Amazon S3. To avoid this, make sure that your S3 bucket is available, and that you configured the correct permissions for Audit Manager to delete resources in your S3 bucket. For an example permissions policy that you can use, see Assessment report destination permissions in the Audit Manager User Guide. For information about the issues that could cause a 403 (Forbidden) or 404 (Not Found) error from Amazon S3, see List of Error Codes in the Amazon Simple Storage Service API Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.reports.delete_assessment_report("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentReportErrorBody
```

**Async**

```python
try:
    response = await async_client.reports.delete_assessment_report("some example string", "some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>assessment_id</code> | <code>str</code> | The unique identifier for the assessment. |
| <code>assessment_report_id</code> | <code>str</code> | The unique identifier for the assessment report. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[DeleteAssessmentReportErrorBody](amazon_audit_manager/errors/delete_assessment_report_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_reports(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAssessmentReportsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of assessment reports created in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.reports.list_assessment_reports()
    # TODO: Handle 'response' of type ListAssessmentReportsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentReportsErrorBody
```

**Async**

```python
try:
    response = await async_client.reports.list_assessment_reports()
    # TODO: Handle 'response' of type ListAssessmentReportsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token that's used to fetch the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Represents the maximum number of results on a page or for an API request call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAssessmentReportsResponse](amazon_audit_manager/models/list_assessment_reports_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListAssessmentReportsErrorBody](amazon_audit_manager/errors/list_assessment_reports_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SettingsApi

> Source: [SettingsApi](amazon_audit_manager/apis/settings_api.py)

<details>
<summary><code>def get_settings(attribute: AttributeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> GetSettingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the settings for a specified Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.settings_api.get_settings(Attribute.ALL)
    # TODO: Handle 'response' of type GetSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSettingsErrorBody
```

**Async**

```python
try:
    response = await async_client.settings_api.get_settings(Attribute.ALL)
    # TODO: Handle 'response' of type GetSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attribute</code> | <code>[AttributeOrStr](amazon_audit_manager/models/enums/attribute.py)</code> | The list of setting attribute enum values. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSettingsResponse](amazon_audit_manager/models/get_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[GetSettingsErrorBody](amazon_audit_manager/errors/get_settings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_settings(*, body: SettingsRequest | SettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateSettingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates Audit Manager settings for the current account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.settings_api.update_settings()
    # TODO: Handle 'response' of type UpdateSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSettingsErrorBody
```

**Async**

```python
try:
    response = await async_client.settings_api.update_settings()
    # TODO: Handle 'response' of type UpdateSettingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SettingsRequest](amazon_audit_manager/models/settings_request.py) \| [SettingsRequestDict](amazon_audit_manager/models/settings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateSettingsResponse](amazon_audit_manager/models/update_settings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UpdateSettingsErrorBody](amazon_audit_manager/errors/update_settings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_audit_manager/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_audit_manager/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags for the specified resource in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_audit_manager/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_audit_manager/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags the specified resource in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>body</code> | <code>[TagsRequest](amazon_audit_manager/models/tags_request.py) \| [TagsRequestDict](amazon_audit_manager/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_audit_manager/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from a resource in Audit Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the specified resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The name or key of the tag. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_audit_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_audit_manager/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_audit_manager/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_audit_manager/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_audit_manager/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_audit_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_audit_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

