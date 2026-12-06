from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.validation_exception import ValidationException

DeregisterOrganizationAdminAccountErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ResourceNotFoundException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeregisterOrganizationAdminAccountError:
    def map(self, status_code: int, content: bytes) -> DeregisterOrganizationAdminAccountErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


deregister_organization_admin_account_error_mapper: Final[
    ErrorMapper[DeregisterOrganizationAdminAccountErrorBody]
] = _DeregisterOrganizationAdminAccountError()
