from __future__ import annotations

from typing import Any

import httpx


class AdministrateError(Exception):
    """Base exception for all Administrate SDK errors."""

    message: str

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class APIError(AdministrateError):
    """An error response from the Administrate API."""

    status_code: int
    response: httpx.Response
    body: Any

    def __init__(
        self, message: str, *, status_code: int, response: httpx.Response, body: Any
    ) -> None:
        self.status_code = status_code
        self.response = response
        self.body = body
        super().__init__(message)


class AuthenticationError(APIError):
    """401 Unauthorized — invalid or missing API key."""


class PermissionDeniedError(APIError):
    """403 Forbidden — insufficient permissions."""


class NotFoundError(APIError):
    """404 Not Found — resource does not exist."""


class ValidationError(APIError):
    """422 Unprocessable Entity — invalid request parameters."""


class RateLimitError(APIError):
    """429 Too Many Requests — rate limit exceeded."""

    retry_after: float | None

    def __init__(
        self,
        message: str,
        *,
        status_code: int,
        response: httpx.Response,
        body: Any,
        retry_after: float | None = None,
    ) -> None:
        self.retry_after = retry_after
        super().__init__(message, status_code=status_code, response=response, body=body)


class InternalServerError(APIError):
    """5xx Server Error — something went wrong on the server."""


class ConnectionError(AdministrateError):
    """Failed to connect to the Administrate API."""


class TimeoutError(AdministrateError):
    """Request to the Administrate API timed out."""


_STATUS_CODE_MAP: dict[int, type[APIError]] = {
    401: AuthenticationError,
    403: PermissionDeniedError,
    404: NotFoundError,
    422: ValidationError,
    429: RateLimitError,
}


def _raise_for_status(response: httpx.Response) -> None:
    """Raise a typed exception for non-2xx responses."""
    if response.is_success:
        return

    try:
        body = response.json()
    except Exception:
        body = response.text

    message = body.get("error", response.reason_phrase) if isinstance(body, dict) else str(body)

    status_code = response.status_code

    exc_class = _STATUS_CODE_MAP.get(status_code)
    if exc_class is not None:
        if exc_class is RateLimitError:
            retry_after_raw = response.headers.get("Retry-After")
            retry_after = float(retry_after_raw) if retry_after_raw else None
            raise RateLimitError(
                message,
                status_code=status_code,
                response=response,
                body=body,
                retry_after=retry_after,
            )
        raise exc_class(message, status_code=status_code, response=response, body=body)

    if 500 <= status_code < 600:
        raise InternalServerError(message, status_code=status_code, response=response, body=body)

    raise APIError(message, status_code=status_code, response=response, body=body)
