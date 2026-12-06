from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.validation_exception import ValidationException

ListAssessmentFrameworksErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListAssessmentFrameworksError:
    def map(self, status_code: int, content: bytes) -> ListAssessmentFrameworksErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_assessment_frameworks_error_mapper: Final[
    ErrorMapper[ListAssessmentFrameworksErrorBody]
] = _ListAssessmentFrameworksError()
