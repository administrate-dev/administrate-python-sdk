from __future__ import annotations

import httpx
import pytest
import respx

from administrate._exceptions import InternalServerError, TimeoutError
from administrate._transport import AsyncTransport, Transport

BASE_URL = "https://app.administrate.dev/api/v1"
API_KEY = "sk_live_test123"


class TestTransport:
    def test_retry_on_429_with_retry_after(self):
        with respx.mock(base_url=BASE_URL) as router:
            route = router.get("/test").mock(
                side_effect=[
                    httpx.Response(429, json={"error": "rate limit"}, headers={"Retry-After": "0"}),
                    httpx.Response(200, json={"ok": True}),
                ]
            )
            transport = Transport(api_key=API_KEY, max_retries=1)
            resp = transport.request("GET", "test")
            assert resp.status_code == 200
            assert route.call_count == 2
            transport.close()

    def test_retry_on_500(self):
        with respx.mock(base_url=BASE_URL) as router:
            route = router.get("/test").mock(
                side_effect=[
                    httpx.Response(500, json={"error": "server error"}),
                    httpx.Response(200, json={"ok": True}),
                ]
            )
            transport = Transport(api_key=API_KEY, max_retries=1)
            resp = transport.request("GET", "test")
            assert resp.status_code == 200
            assert route.call_count == 2
            transport.close()

    def test_no_retry_when_max_retries_zero(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/test").mock(
                return_value=httpx.Response(500, json={"error": "server error"})
            )
            transport = Transport(api_key=API_KEY, max_retries=0)
            with pytest.raises(InternalServerError):
                transport.request("GET", "test")
            transport.close()

    def test_timeout_raises_timeout_error(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/test").mock(side_effect=httpx.ReadTimeout("timed out"))
            transport = Transport(api_key=API_KEY, max_retries=0)
            with pytest.raises(TimeoutError):
                transport.request("GET", "test")
            transport.close()

    def test_sets_authorization_header(self):
        with respx.mock(base_url=BASE_URL) as router:
            route = router.get("/test").mock(return_value=httpx.Response(200, json={}))
            transport = Transport(api_key=API_KEY, max_retries=0)
            transport.request("GET", "test")
            assert route.calls[0].request.headers["Authorization"] == f"Bearer {API_KEY}"
            transport.close()

    def test_sets_user_agent(self):
        with respx.mock(base_url=BASE_URL) as router:
            route = router.get("/test").mock(return_value=httpx.Response(200, json={}))
            transport = Transport(api_key=API_KEY, max_retries=0)
            transport.request("GET", "test")
            assert "administrate-python/" in route.calls[0].request.headers["User-Agent"]
            transport.close()


class TestAsyncTransport:
    async def test_retry_on_429(self):
        with respx.mock(base_url=BASE_URL) as router:
            route = router.get("/test").mock(
                side_effect=[
                    httpx.Response(429, json={"error": "rate limit"}, headers={"Retry-After": "0"}),
                    httpx.Response(200, json={"ok": True}),
                ]
            )
            transport = AsyncTransport(api_key=API_KEY, max_retries=1)
            resp = await transport.request("GET", "test")
            assert resp.status_code == 200
            assert route.call_count == 2
            await transport.close()

    async def test_retry_on_500(self):
        with respx.mock(base_url=BASE_URL) as router:
            route = router.get("/test").mock(
                side_effect=[
                    httpx.Response(500, json={"error": "server error"}),
                    httpx.Response(200, json={"ok": True}),
                ]
            )
            transport = AsyncTransport(api_key=API_KEY, max_retries=1)
            resp = await transport.request("GET", "test")
            assert resp.status_code == 200
            assert route.call_count == 2
            await transport.close()

    async def test_no_retry_when_max_retries_zero(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/test").mock(
                return_value=httpx.Response(500, json={"error": "server error"})
            )
            transport = AsyncTransport(api_key=API_KEY, max_retries=0)
            with pytest.raises(InternalServerError):
                await transport.request("GET", "test")
            await transport.close()

    async def test_timeout_raises_timeout_error(self):
        with respx.mock(base_url=BASE_URL) as router:
            router.get("/test").mock(side_effect=httpx.ReadTimeout("timed out"))
            transport = AsyncTransport(api_key=API_KEY, max_retries=0)
            with pytest.raises(TimeoutError):
                await transport.request("GET", "test")
            await transport.close()
