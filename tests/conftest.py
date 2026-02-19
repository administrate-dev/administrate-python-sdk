from __future__ import annotations

import pytest
import respx

from administrate import Administrate, AsyncAdministrate

BASE_URL = "https://app.administrate.dev/api/v1"
TEST_API_KEY = "sk_live_test_key_12345"


@pytest.fixture
def mock_api():
    """Provide a respx mock router for API calls."""
    with respx.mock(base_url=BASE_URL) as router:
        yield router


@pytest.fixture
def client(mock_api: respx.MockRouter) -> Administrate:
    """Provide a sync Administrate client with retries disabled."""
    return Administrate(api_key=TEST_API_KEY, max_retries=0)


@pytest.fixture
def async_client(mock_api: respx.MockRouter) -> AsyncAdministrate:
    """Provide an async Administrate client with retries disabled."""
    return AsyncAdministrate(api_key=TEST_API_KEY, max_retries=0)


def paginated_response(data: list, page: int = 1, per_page: int = 25, total: int | None = None):
    """Helper to build a paginated API response."""
    if total is None:
        total = len(data)
    total_pages = max(1, (total + per_page - 1) // per_page)
    return {
        "data": data,
        "meta": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": total_pages,
            "has_more": page < total_pages,
        },
    }
