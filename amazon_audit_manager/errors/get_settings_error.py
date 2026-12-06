from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException

GetSettingsErrorBody: TypeAlias = AccessDeniedException | InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _GetSettingsError:
    def map(self, status_code: int, content: bytes) -> GetSettingsErrorBody:
        match status_code:
            case 403:
                return decode_json[AccessDeniedException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_settings_error_mapper: Final[ErrorMapper[GetSettingsErrorBody]] = _GetSettingsError()
