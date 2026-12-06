from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_insights_by_assessment_error import (
    GetInsightsByAssessmentErrorBody,
    get_insights_by_assessment_error_mapper,
)
from ..errors.get_insights_error import GetInsightsErrorBody, get_insights_error_mapper
from ..errors.list_assessment_control_insights_by_control_domain_error import (
    ListAssessmentControlInsightsByControlDomainErrorBody,
    list_assessment_control_insights_by_control_domain_error_mapper,
)
from ..errors.list_control_domain_insights_by_assessment_error import (
    ListControlDomainInsightsByAssessmentErrorBody,
    list_control_domain_insights_by_assessment_error_mapper,
)
from ..errors.list_control_domain_insights_error import (
    ListControlDomainInsightsErrorBody,
    list_control_domain_insights_error_mapper,
)
from ..errors.list_control_insights_by_control_domain_error import (
    ListControlInsightsByControlDomainErrorBody,
    list_control_insights_by_control_domain_error_mapper,
)
from ..models.get_insights_by_assessment_response import GetInsightsByAssessmentResponse
from ..models.get_insights_response import GetInsightsResponse
from ..models.list_assessment_control_insights_by_control_domain_response import (
    ListAssessmentControlInsightsByControlDomainResponse,
)
from ..models.list_control_domain_insights_by_assessment_response import ListControlDomainInsightsByAssessmentResponse
from ..models.list_control_domain_insights_response import ListControlDomainInsightsResponse
from ..models.list_control_insights_by_control_domain_response import ListControlInsightsByControlDomainResponse
from ..server.server import Server


class InsightsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InsightsApiWithRawResponse(client, server, auth)

    def get_insights(self, *, request_options: RequestOptionsOrDict | None = None) -> GetInsightsResponse:
        """Gets the latest analytics data for all your current active assessments.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ``error`` is ``AccessDeniedException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_insights(request_options=request_options))

    def get_insights_by_assessment(
        self, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInsightsByAssessmentResponse:
        """Gets the latest analytics data for a specific active assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_insights_by_assessment(assessment_id, request_options=request_options)
        )

    def list_assessment_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssessmentControlInsightsByControlDomainResponse:
        """Lists the latest analytics data for controls within a specific control domain and a specific active
        assessment. Control insights are listed only if the control belongs to the control domain and assessment that
        was specified. Moreover, the control must have collected evidence on the lastUpdated date of
        controlInsightsByAssessment. If neither of these conditions are met, no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_assessment_control_insights_by_control_domain(
                control_domain_id,
                assessment_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_control_domain_insights(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListControlDomainInsightsResponse:
        """Lists the latest analytics data for control domains across all of your active assessments. Audit Manager
        supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how
        to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API
        Reference. A control domain is listed only if at least one of the controls within that domain collected evidence
        on the lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that
        control domain.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_control_domain_insights(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_control_domain_insights_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListControlDomainInsightsByAssessmentResponse:
        """Lists analytics data for control domains within a specified active assessment. Audit Manager supports the
        control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a
        list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. A
        control domain is listed only if at least one of the controls within that domain collected evidence on the
        lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that domain.

        Args:
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_control_domain_insights_by_assessment(
                assessment_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListControlInsightsByControlDomainResponse:
        """Lists the latest analytics data for controls within a specific control domain across all active assessments.
        Control insights are listed only if the control belongs to the control domain that was specified and the control
        collected evidence on the lastUpdated date of controlInsightsMetadata. If neither of these conditions are met,
        no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_control_insights_by_control_domain(
                control_domain_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InsightsApiWithRawResponse:
        return self._with_raw_response


class AsyncInsightsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInsightsApiWithRawResponse(client, server, auth)

    async def get_insights(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> GetInsightsResponse:
        """Gets the latest analytics data for all your current active assessments.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ``error`` is ``AccessDeniedException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_insights(request_options=request_options))

    async def get_insights_by_assessment(
        self, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInsightsByAssessmentResponse:
        """Gets the latest analytics data for a specific active assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_insights_by_assessment(assessment_id, request_options=request_options)
        )

    async def list_assessment_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssessmentControlInsightsByControlDomainResponse:
        """Lists the latest analytics data for controls within a specific control domain and a specific active
        assessment. Control insights are listed only if the control belongs to the control domain and assessment that
        was specified. Moreover, the control must have collected evidence on the lastUpdated date of
        controlInsightsByAssessment. If neither of these conditions are met, no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_assessment_control_insights_by_control_domain(
                control_domain_id,
                assessment_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_control_domain_insights(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListControlDomainInsightsResponse:
        """Lists the latest analytics data for control domains across all of your active assessments. Audit Manager
        supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how
        to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API
        Reference. A control domain is listed only if at least one of the controls within that domain collected evidence
        on the lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that
        control domain.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_control_domain_insights(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_control_domain_insights_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListControlDomainInsightsByAssessmentResponse:
        """Lists analytics data for control domains within a specified active assessment. Audit Manager supports the
        control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a
        list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. A
        control domain is listed only if at least one of the controls within that domain collected evidence on the
        lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that domain.

        Args:
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_control_domain_insights_by_assessment(
                assessment_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListControlInsightsByControlDomainResponse:
        """Lists the latest analytics data for controls within a specific control domain across all active assessments.
        Control insights are listed only if the control belongs to the control domain that was specified and the control
        collected evidence on the lastUpdated date of controlInsightsMetadata. If neither of these conditions are met,
        no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_control_insights_by_control_domain(
                control_domain_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInsightsApiWithRawResponse:
        return self._with_raw_response


class InsightsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_insights(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInsightsResponse, GetInsightsErrorBody]:
        """Gets the latest analytics data for all your current active assessments.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInsightsResponse],
            error_mapper=get_insights_error_mapper,
            request_options=request_options,
        )

    def get_insights_by_assessment(
        self, assessment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInsightsByAssessmentResponse, GetInsightsByAssessmentErrorBody]:
        """Gets the latest analytics data for a specific active assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInsightsByAssessmentResponse],
            error_mapper=get_insights_by_assessment_error_mapper,
            request_options=request_options,
        )

    def list_assessment_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListAssessmentControlInsightsByControlDomainResponse, ListAssessmentControlInsightsByControlDomainErrorBody
    ]:
        """Lists the latest analytics data for controls within a specific control domain and a specific active
        assessment. Control insights are listed only if the control belongs to the control domain and assessment that
        was specified. Moreover, the control must have collected evidence on the lastUpdated date of
        controlInsightsByAssessment. If neither of these conditions are met, no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/controls-by-assessment"),
            query_params=[
                param[str]("controlDomainId", control_domain_id),
                param[str]("assessmentId", assessment_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssessmentControlInsightsByControlDomainResponse],
            error_mapper=list_assessment_control_insights_by_control_domain_error_mapper,
            request_options=request_options,
        )

    def list_control_domain_insights(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlDomainInsightsResponse, ListControlDomainInsightsErrorBody]:
        """Lists the latest analytics data for control domains across all of your active assessments. Audit Manager
        supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how
        to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API
        Reference. A control domain is listed only if at least one of the controls within that domain collected evidence
        on the lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that
        control domain.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/control-domains"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListControlDomainInsightsResponse],
            error_mapper=list_control_domain_insights_error_mapper,
            request_options=request_options,
        )

    def list_control_domain_insights_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlDomainInsightsByAssessmentResponse, ListControlDomainInsightsByAssessmentErrorBody]:
        """Lists analytics data for control domains within a specified active assessment. Audit Manager supports the
        control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a
        list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. A
        control domain is listed only if at least one of the controls within that domain collected evidence on the
        lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that domain.

        Args:
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/control-domains-by-assessment"),
            query_params=[
                param[str]("assessmentId", assessment_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListControlDomainInsightsByAssessmentResponse],
            error_mapper=list_control_domain_insights_by_assessment_error_mapper,
            request_options=request_options,
        )

    def list_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlInsightsByControlDomainResponse, ListControlInsightsByControlDomainErrorBody]:
        """Lists the latest analytics data for controls within a specific control domain across all active assessments.
        Control insights are listed only if the control belongs to the control domain that was specified and the control
        collected evidence on the lastUpdated date of controlInsightsMetadata. If neither of these conditions are met,
        no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/controls"),
            query_params=[
                param[str]("controlDomainId", control_domain_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListControlInsightsByControlDomainResponse],
            error_mapper=list_control_insights_by_control_domain_error_mapper,
            request_options=request_options,
        )


class AsyncInsightsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_insights(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInsightsResponse, GetInsightsErrorBody]:
        """Gets the latest analytics data for all your current active assessments.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInsightsResponse],
            error_mapper=get_insights_error_mapper,
            request_options=request_options,
        )

    async def get_insights_by_assessment(
        self, assessment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInsightsByAssessmentResponse, GetInsightsByAssessmentErrorBody]:
        """Gets the latest analytics data for a specific active assessment.

        Args:
            assessment_id: The unique identifier for the assessment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/assessments/{assessmentId}"),
            path_params=[param[str]("assessmentId", assessment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInsightsByAssessmentResponse],
            error_mapper=get_insights_by_assessment_error_mapper,
            request_options=request_options,
        )

    async def list_assessment_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListAssessmentControlInsightsByControlDomainResponse, ListAssessmentControlInsightsByControlDomainErrorBody
    ]:
        """Lists the latest analytics data for controls within a specific control domain and a specific active
        assessment. Control insights are listed only if the control belongs to the control domain and assessment that
        was specified. Moreover, the control must have collected evidence on the lastUpdated date of
        controlInsightsByAssessment. If neither of these conditions are met, no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/controls-by-assessment"),
            query_params=[
                param[str]("controlDomainId", control_domain_id),
                param[str]("assessmentId", assessment_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssessmentControlInsightsByControlDomainResponse],
            error_mapper=list_assessment_control_insights_by_control_domain_error_mapper,
            request_options=request_options,
        )

    async def list_control_domain_insights(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlDomainInsightsResponse, ListControlDomainInsightsErrorBody]:
        """Lists the latest analytics data for control domains across all of your active assessments. Audit Manager
        supports the control domains that are provided by Amazon Web Services Control Catalog. For information about how
        to find a list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API
        Reference. A control domain is listed only if at least one of the controls within that domain collected evidence
        on the lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that
        control domain.

        Args:
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/control-domains"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListControlDomainInsightsResponse],
            error_mapper=list_control_domain_insights_error_mapper,
            request_options=request_options,
        )

    async def list_control_domain_insights_by_assessment(
        self,
        assessment_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlDomainInsightsByAssessmentResponse, ListControlDomainInsightsByAssessmentErrorBody]:
        """Lists analytics data for control domains within a specified active assessment. Audit Manager supports the
        control domains that are provided by Amazon Web Services Control Catalog. For information about how to find a
        list of available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference. A
        control domain is listed only if at least one of the controls within that domain collected evidence on the
        lastUpdated date of controlDomainInsights. If this condition isn’t met, no data is listed for that domain.

        Args:
            assessment_id: The unique identifier for the active assessment.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/control-domains-by-assessment"),
            query_params=[
                param[str]("assessmentId", assessment_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListControlDomainInsightsByAssessmentResponse],
            error_mapper=list_control_domain_insights_by_assessment_error_mapper,
            request_options=request_options,
        )

    async def list_control_insights_by_control_domain(
        self,
        control_domain_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListControlInsightsByControlDomainResponse, ListControlInsightsByControlDomainErrorBody]:
        """Lists the latest analytics data for controls within a specific control domain across all active assessments.
        Control insights are listed only if the control belongs to the control domain that was specified and the control
        collected evidence on the lastUpdated date of controlInsightsMetadata. If neither of these conditions are met,
        no data is listed for that control.

        Args:
            control_domain_id: The unique identifier for the control domain. Audit Manager supports the control domains
                that are provided by Amazon Web Services Control Catalog. For information about how to find a list of
                available control domains, see ListDomains in the Amazon Web Services Control Catalog API Reference.
            next_token: The pagination token that's used to fetch the next set of results.
            max_results: Represents the maximum number of results on a page or for an API request call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/insights/controls"),
            query_params=[
                param[str]("controlDomainId", control_domain_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListControlInsightsByControlDomainResponse],
            error_mapper=list_control_insights_by_control_domain_error_mapper,
            request_options=request_options,
        )
