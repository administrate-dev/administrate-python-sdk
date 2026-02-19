from __future__ import annotations

import httpx
import respx

from administrate import Administrate, AsyncAdministrate
from tests.conftest import BASE_URL, TEST_API_KEY, paginated_response

_TS = "2025-01-01T00:00:00Z"


def _client_data(id: str, name: str) -> dict:
    return {
        "id": id,
        "name": name,
        "n8n_instances_count": 0,
        "created_at": _TS,
        "updated_at": _TS,
    }


class TestSyncPagination:
    def test_auto_pagination_across_pages(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/clients").mock(
                side_effect=[
                    httpx.Response(
                        200,
                        json=paginated_response(
                            [_client_data("com_1", "A")],
                            page=1, per_page=1, total=3,
                        ),
                    ),
                    httpx.Response(
                        200,
                        json=paginated_response(
                            [_client_data("com_2", "B")],
                            page=2, per_page=1, total=3,
                        ),
                    ),
                    httpx.Response(
                        200,
                        json=paginated_response(
                            [_client_data("com_3", "C")],
                            page=3, per_page=1, total=3,
                        ),
                    ),
                ]
            )
            client = Administrate(api_key=TEST_API_KEY, max_retries=0)
            results = list(client.clients.list(per_page=1))
            assert len(results) == 3
            assert results[0].name == "A"
            assert results[2].name == "C"
            client.close()

    def test_first_page_only(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/clients").mock(
                return_value=httpx.Response(
                    200,
                    json=paginated_response(
                        [_client_data("com_1", "A")],
                        page=1, per_page=1, total=3,
                    ),
                )
            )
            client = Administrate(api_key=TEST_API_KEY, max_retries=0)
            page = client.clients.list(per_page=1).first_page()
            assert len(page) == 1
            assert page.has_more is True
            client.close()

    def test_empty_results(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/clients").mock(
                return_value=httpx.Response(
                    200,
                    json=paginated_response([], page=1, per_page=25, total=0),
                )
            )
            client = Administrate(api_key=TEST_API_KEY, max_retries=0)
            results = list(client.clients.list())
            assert len(results) == 0
            client.close()


class TestAsyncPagination:
    async def test_auto_pagination_across_pages(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/clients").mock(
                side_effect=[
                    httpx.Response(
                        200,
                        json=paginated_response(
                            [_client_data("com_1", "A")],
                            page=1, per_page=1, total=2,
                        ),
                    ),
                    httpx.Response(
                        200,
                        json=paginated_response(
                            [_client_data("com_2", "B")],
                            page=2, per_page=1, total=2,
                        ),
                    ),
                ]
            )
            client = AsyncAdministrate(api_key=TEST_API_KEY, max_retries=0)
            results = []
            async for item in client.clients.list(per_page=1):
                results.append(item)
            assert len(results) == 2
            assert results[0].name == "A"
            assert results[1].name == "B"
            await client.close()

    async def test_first_page_only(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/clients").mock(
                return_value=httpx.Response(
                    200,
                    json=paginated_response(
                        [_client_data("com_1", "A")],
                        page=1, per_page=1, total=3,
                    ),
                )
            )
            client = AsyncAdministrate(api_key=TEST_API_KEY, max_retries=0)
            page = await client.clients.list(per_page=1).first_page()
            assert len(page) == 1
            assert page.has_more is True
            await client.close()
