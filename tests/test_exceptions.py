from __future__ import annotations

import httpx
import pytest

from administrate._exceptions import (
    APIError,
    AuthenticationError,
    InternalServerError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ValidationError,
    _raise_for_status,
)


def _make_response(status_code: int, json_body: dict | None = None) -> httpx.Response:
    if json_body is None:
        json_body = {"error": "Something went wrong"}
    return httpx.Response(status_code, json=json_body, request=httpx.Request("GET", "https://test"))


class TestRaiseForStatus:
    def test_success_does_not_raise(self):
        resp = _make_response(200)
        _raise_for_status(resp)  # should not raise

    def test_401_raises_authentication_error(self):
        with pytest.raises(AuthenticationError) as exc_info:
            _raise_for_status(_make_response(401, {"error": "Invalid token"}))
        assert exc_info.value.status_code == 401

    def test_403_raises_permission_denied_error(self):
        with pytest.raises(PermissionDeniedError) as exc_info:
            _raise_for_status(_make_response(403, {"error": "Forbidden"}))
        assert exc_info.value.status_code == 403

    def test_404_raises_not_found_error(self):
        with pytest.raises(NotFoundError) as exc_info:
            _raise_for_status(_make_response(404, {"error": "Not found"}))
        assert exc_info.value.status_code == 404
        assert exc_info.value.message == "Not found"

    def test_422_raises_validation_error(self):
        with pytest.raises(ValidationError) as exc_info:
            _raise_for_status(_make_response(422, {"error": "Name is required"}))
        assert exc_info.value.status_code == 422
        assert exc_info.value.message == "Name is required"

    def test_429_raises_rate_limit_error(self):
        resp = httpx.Response(
            429,
            json={"error": "Rate limit exceeded"},
            headers={"Retry-After": "5"},
            request=httpx.Request("GET", "https://test"),
        )
        with pytest.raises(RateLimitError) as exc_info:
            _raise_for_status(resp)
        assert exc_info.value.status_code == 429
        assert exc_info.value.retry_after == 5.0

    def test_429_without_retry_after(self):
        resp = _make_response(429, {"error": "Rate limit"})
        with pytest.raises(RateLimitError) as exc_info:
            _raise_for_status(resp)
        assert exc_info.value.retry_after is None

    def test_500_raises_internal_server_error(self):
        with pytest.raises(InternalServerError) as exc_info:
            _raise_for_status(_make_response(500, {"error": "Internal error"}))
        assert exc_info.value.status_code == 500

    def test_502_raises_internal_server_error(self):
        with pytest.raises(InternalServerError):
            _raise_for_status(_make_response(502))

    def test_unknown_4xx_raises_api_error(self):
        with pytest.raises(APIError) as exc_info:
            _raise_for_status(_make_response(418))
        assert exc_info.value.status_code == 418

    def test_non_json_body(self):
        resp = httpx.Response(
            500,
            text="Internal Server Error",
            request=httpx.Request("GET", "https://test"),
        )
        with pytest.raises(InternalServerError):
            _raise_for_status(resp)
