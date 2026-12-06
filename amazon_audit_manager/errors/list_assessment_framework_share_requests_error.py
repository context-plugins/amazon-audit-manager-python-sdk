from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.validation_exception import ValidationException

ListAssessmentFrameworkShareRequestsErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListAssessmentFrameworkShareRequestsError:
    def map(self, status_code: int, content: bytes) -> ListAssessmentFrameworkShareRequestsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_assessment_framework_share_requests_error_mapper: Final[
    ErrorMapper[ListAssessmentFrameworkShareRequestsErrorBody]
] = _ListAssessmentFrameworkShareRequestsError()
