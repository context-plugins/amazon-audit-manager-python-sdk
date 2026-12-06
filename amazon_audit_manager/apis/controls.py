from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_control_error import CreateControlErrorBody, create_control_error_mapper
from ..errors.delete_control_error import DeleteControlErrorBody, delete_control_error_mapper
from ..errors.get_control_error import GetControlErrorBody, get_control_error_mapper
from ..errors.list_controls_error import ListControlsErrorBody, list_controls_error_mapper
from ..errors.update_assessment_control_error import (
    UpdateAssessmentControlErrorBody,
    update_assessment_control_error_mapper,
)
from ..errors.update_control_error import UpdateControlErrorBody, update_control_error_mapper
from ..models.assessments_control_sets_controls_control_id_request import (
    AssessmentsControlSetsControlsControlIdRequest,
    AssessmentsControlSetsControlsControlIdRequestDict,
)
from ..models.controls_request import ControlsRequest, ControlsRequestDict
from ..models.controls_request_update_control import ControlsRequestUpdateControl, ControlsRequestUpdateControlDict
from ..models.create_control_response import CreateControlResponse
from ..models.enums.control_type import ControlTypeOrStr
from ..models.get_control_response import GetControlResponse
from ..models.list_controls_response import ListControlsResponse
from ..models.update_assessment_control_response import UpdateAssessmentControlResponse
from ..models.update_control_response import UpdateControlResponse
from ..server.server import Server


class Controls:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ControlsWithRawResponse(client, server, auth)

    def create_control(
        self,
        *,
        body: ControlsRequest | ControlsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateControlResponse:
        """Creates a new custom control in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_control(body=body, request_options=request_options))

    def delete_control(self, control_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a custom control in Audit Manager. When you invoke this operation, the custom control is deleted from
        any frameworks or assessments that it’s currently part of. As a result, Audit Manager will stop collecting
        evidence for that custom control in all of your assessments. This includes assessments that you previously
        created before you deleted the custom control.

        Args:
            control_id: The unique identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_control(control_id, request_options=request_options))

    def get_control(
        self, control_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetControlResponse:
        """Gets information about a specified control.

        Args:
            control_id: The identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_control(control_id, request_options=request_options))

    def list_controls(
        self,
        control_type: ControlTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        control_catalog_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListControlsResponse:
        """Returns a list of controls from Audit Manager.

        Args:
            control_type: A filter that narrows the list of controls to a specific type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results on a page or for an API request call.
            control_catalog_id: A filter that narrows the list of controls to a specific resource from the Amazon Web
                Services Control Catalog. To use this parameter, specify the ARN of the Control Catalog resource. You
                can specify either a control domain, a control objective, or a common control. For information about how
                to find the ARNs for these resources, see ListDomains , ListObjectives , and ListCommonControls . You
                can only filter by one Control Catalog resource at a time. Specifying multiple resource ARNs isn’t
                currently supported. If you want to filter by more than one ARN, we recommend that you run the
                ListControl
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_controls(
                control_type,
                next_token=next_token,
                max_results=max_results,
                control_catalog_id=control_catalog_id,
                request_options=request_options,
            ),
        )

    def update_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdRequest | AssessmentsControlSetsControlsControlIdRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentControlResponse:
        """Updates a control within an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_assessment_control(
                assessment_id, control_set_id, control_id, body=body, request_options=request_options
            ),
        )

    def update_control(
        self,
        control_id: str,
        *,
        body: ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateControlResponse:
        """Updates a custom control in Audit Manager.

        Args:
            control_id: The identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_control(control_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ControlsWithRawResponse:
        return self._with_raw_response


class AsyncControls:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncControlsWithRawResponse(client, server, auth)

    async def create_control(
        self,
        *,
        body: ControlsRequest | ControlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateControlResponse:
        """Creates a new custom control in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_control(body=body, request_options=request_options))

    async def delete_control(
        self, control_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom control in Audit Manager. When you invoke this operation, the custom control is deleted from
        any frameworks or assessments that it’s currently part of. As a result, Audit Manager will stop collecting
        evidence for that custom control in all of your assessments. This includes assessments that you previously
        created before you deleted the custom control.

        Args:
            control_id: The unique identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_control(control_id, request_options=request_options))

    async def get_control(
        self, control_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetControlResponse:
        """Gets information about a specified control.

        Args:
            control_id: The identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_control(control_id, request_options=request_options))

    async def list_controls(
        self,
        control_type: ControlTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        control_catalog_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListControlsResponse:
        """Returns a list of controls from Audit Manager.

        Args:
            control_type: A filter that narrows the list of controls to a specific type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results on a page or for an API request call.
            control_catalog_id: A filter that narrows the list of controls to a specific resource from the Amazon Web
                Services Control Catalog. To use this parameter, specify the ARN of the Control Catalog resource. You
                can specify either a control domain, a control objective, or a common control. For information about how
                to find the ARNs for these resources, see ListDomains , ListObjectives , and ListCommonControls . You
                can only filter by one Control Catalog resource at a time. Specifying multiple resource ARNs isn’t
                currently supported. If you want to filter by more than one ARN, we recommend that you run the
                ListControl
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_controls(
                control_type,
                next_token=next_token,
                max_results=max_results,
                control_catalog_id=control_catalog_id,
                request_options=request_options,
            ),
        )

    async def update_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdRequest | AssessmentsControlSetsControlsControlIdRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAssessmentControlResponse:
        """Updates a control within an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_assessment_control(
                assessment_id, control_set_id, control_id, body=body, request_options=request_options
            ),
        )

    async def update_control(
        self,
        control_id: str,
        *,
        body: ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateControlResponse:
        """Updates a custom control in Audit Manager.

        Args:
            control_id: The identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_control(control_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncControlsWithRawResponse:
        return self._with_raw_response


class ControlsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_control(
        self,
        *,
        body: ControlsRequest | ControlsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateControlResponse, CreateControlErrorBody]:
        """Creates a new custom control in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/controls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ControlsRequest | ControlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateControlResponse],
            error_mapper=create_control_error_mapper,
            request_options=request_options,
        )

    def delete_control(
        self, control_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteControlErrorBody]:
        """Deletes a custom control in Audit Manager. When you invoke this operation, the custom control is deleted from
        any frameworks or assessments that it’s currently part of. As a result, Audit Manager will stop collecting
        evidence for that custom control in all of your assessments. This includes assessments that you previously
        created before you deleted the custom control.

        Args:
            control_id: The unique identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/controls/{controlId}"),
            path_params=[param[str]("controlId", control_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_control_error_mapper,
            request_options=request_options,
        )

    def get_control(
        self, control_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetControlResponse, GetControlErrorBody]:
        """Gets information about a specified control.

        Args:
            control_id: The identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/controls/{controlId}"),
            path_params=[param[str]("controlId", control_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetControlResponse],
            error_mapper=get_control_error_mapper,
            request_options=request_options,
        )

    def list_controls(
        self,
        control_type: ControlTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        control_catalog_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlsResponse, ListControlsErrorBody]:
        """Returns a list of controls from Audit Manager.

        Args:
            control_type: A filter that narrows the list of controls to a specific type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results on a page or for an API request call.
            control_catalog_id: A filter that narrows the list of controls to a specific resource from the Amazon Web
                Services Control Catalog. To use this parameter, specify the ARN of the Control Catalog resource. You
                can specify either a control domain, a control objective, or a common control. For information about how
                to find the ARNs for these resources, see ListDomains , ListObjectives , and ListCommonControls . You
                can only filter by one Control Catalog resource at a time. Specifying multiple resource ARNs isn’t
                currently supported. If you want to filter by more than one ARN, we recommend that you run the
                ListControl
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/controls"),
            query_params=[
                param[ControlTypeOrStr]("controlType", control_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("controlCatalogId", control_catalog_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListControlsResponse],
            error_mapper=list_controls_error_mapper,
            request_options=request_options,
        )

    def update_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdRequest | AssessmentsControlSetsControlsControlIdRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentControlResponse, UpdateAssessmentControlErrorBody]:
        """Updates a control within an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("controlId", control_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsControlSetsControlsControlIdRequest
                    | AssessmentsControlSetsControlsControlIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAssessmentControlResponse],
            error_mapper=update_assessment_control_error_mapper,
            request_options=request_options,
        )

    def update_control(
        self,
        control_id: str,
        *,
        body: ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateControlResponse, UpdateControlErrorBody]:
        """Updates a custom control in Audit Manager.

        Args:
            control_id: The identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/controls/{controlId}"),
            path_params=[param[str]("controlId", control_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateControlResponse],
            error_mapper=update_control_error_mapper,
            request_options=request_options,
        )


class AsyncControlsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_control(
        self,
        *,
        body: ControlsRequest | ControlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateControlResponse, CreateControlErrorBody]:
        """Creates a new custom control in Audit Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/controls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ControlsRequest | ControlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateControlResponse],
            error_mapper=create_control_error_mapper,
            request_options=request_options,
        )

    async def delete_control(
        self, control_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteControlErrorBody]:
        """Deletes a custom control in Audit Manager. When you invoke this operation, the custom control is deleted from
        any frameworks or assessments that it’s currently part of. As a result, Audit Manager will stop collecting
        evidence for that custom control in all of your assessments. This includes assessments that you previously
        created before you deleted the custom control.

        Args:
            control_id: The unique identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/controls/{controlId}"),
            path_params=[param[str]("controlId", control_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_control_error_mapper,
            request_options=request_options,
        )

    async def get_control(
        self, control_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetControlResponse, GetControlErrorBody]:
        """Gets information about a specified control.

        Args:
            control_id: The identifier for the control.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/controls/{controlId}"),
            path_params=[param[str]("controlId", control_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetControlResponse],
            error_mapper=get_control_error_mapper,
            request_options=request_options,
        )

    async def list_controls(
        self,
        control_type: ControlTypeOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        control_catalog_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlsResponse, ListControlsErrorBody]:
        """Returns a list of controls from Audit Manager.

        Args:
            control_type: A filter that narrows the list of controls to a specific type.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: The maximum number of results on a page or for an API request call.
            control_catalog_id: A filter that narrows the list of controls to a specific resource from the Amazon Web
                Services Control Catalog. To use this parameter, specify the ARN of the Control Catalog resource. You
                can specify either a control domain, a control objective, or a common control. For information about how
                to find the ARNs for these resources, see ListDomains , ListObjectives , and ListCommonControls . You
                can only filter by one Control Catalog resource at a time. Specifying multiple resource ARNs isn’t
                currently supported. If you want to filter by more than one ARN, we recommend that you run the
                ListControl
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/controls"),
            query_params=[
                param[ControlTypeOrStr]("controlType", control_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("controlCatalogId", control_catalog_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListControlsResponse],
            error_mapper=list_controls_error_mapper,
            request_options=request_options,
        )

    async def update_assessment_control(
        self,
        assessment_id: str,
        control_set_id: str,
        control_id: str,
        *,
        body: (
            AssessmentsControlSetsControlsControlIdRequest | AssessmentsControlSetsControlsControlIdRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAssessmentControlResponse, UpdateAssessmentControlErrorBody]:
        """Updates a control within an assessment in Audit Manager.

        Args:
            assessment_id: The unique identifier for the assessment.
            control_set_id: The unique identifier for the control set.
            control_id: The unique identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/assessments/{assessmentId}/controlSets/{controlSetId}/controls/{controlId}"
            ),
            path_params=[
                param[str]("assessmentId", assessment_id),
                param[str]("controlSetId", control_set_id),
                param[str]("controlId", control_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssessmentsControlSetsControlsControlIdRequest
                    | AssessmentsControlSetsControlsControlIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAssessmentControlResponse],
            error_mapper=update_assessment_control_error_mapper,
            request_options=request_options,
        )

    async def update_control(
        self,
        control_id: str,
        *,
        body: ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateControlResponse, UpdateControlErrorBody]:
        """Updates a custom control in Audit Manager.

        Args:
            control_id: The identifier for the control.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/controls/{controlId}"),
            path_params=[param[str]("controlId", control_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ControlsRequestUpdateControl | ControlsRequestUpdateControlDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateControlResponse],
            error_mapper=update_control_error_mapper,
            request_options=request_options,
        )
