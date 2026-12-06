from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException

GetAccountStatusErrorBody: TypeAlias = InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _GetAccountStatusError:
    def map(self, status_code: int, content: bytes) -> GetAccountStatusErrorBody:
        match status_code:
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_account_status_error_mapper: Final[ErrorMapper[GetAccountStatusErrorBody]] = _GetAccountStatusError()
