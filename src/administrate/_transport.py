from __future__ import annotations

import time
from typing import Any

import httpx

from administrate._constants import (
    API_VERSION,
    DEFAULT_BASE_URL,
    DEFAULT_MAX_RETRIES,
    DEFAULT_TIMEOUT,
    SDK_VERSION,
)
from administrate._exceptions import ConnectionError, TimeoutError, _raise_for_status


class Transport:
    """Synchronous HTTP transport with retry and rate-limit handling."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: httpx.Client | None = None,
    ) -> None:
        self._api_key = api_key
        self._base_url = f"{base_url.rstrip('/')}/api/{API_VERSION}"
        self._max_retries = max_retries
        self._owns_client = http_client is None
        self._client = http_client or httpx.Client(
            timeout=timeout,
            headers=self._default_headers(),
        )
        if http_client is not None:
            self._client.headers.update(self._default_headers())

    def _default_headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self._api_key}",
            "User-Agent": f"administrate-python/{SDK_VERSION}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> httpx.Response:
        url = f"{self._base_url}/{path.lstrip('/')}"
        last_exc: Exception | None = None

        for attempt in range(self._max_retries + 1):
            try:
                response = self._client.request(method, url, params=params, json=json)
            except httpx.TimeoutException as exc:
                last_exc = exc
                if attempt < self._max_retries:
                    time.sleep(self._backoff_delay(attempt))
                    continue
                raise TimeoutError(f"Request timed out: {exc}") from exc
            except httpx.ConnectError as exc:
                last_exc = exc
                if attempt < self._max_retries:
                    time.sleep(self._backoff_delay(attempt))
                    continue
                raise ConnectionError(f"Connection failed: {exc}") from exc

            if response.status_code == 429 and attempt < self._max_retries:
                retry_after = response.headers.get("Retry-After")
                delay = float(retry_after) if retry_after else self._backoff_delay(attempt)
                time.sleep(delay)
                continue

            if response.status_code >= 500 and attempt < self._max_retries:
                time.sleep(self._backoff_delay(attempt))
                continue

            _raise_for_status(response)
            return response

        # Should not reach here, but just in case
        if last_exc is not None:
            raise TimeoutError(f"Request failed after {self._max_retries} retries") from last_exc
        _raise_for_status(response)
        return response

    @staticmethod
    def _backoff_delay(attempt: int) -> float:
        return 0.5 * float(2**attempt)

    def close(self) -> None:
        if self._owns_client:
            self._client.close()


class AsyncTransport:
    """Asynchronous HTTP transport with retry and rate-limit handling."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self._api_key = api_key
        self._base_url = f"{base_url.rstrip('/')}/api/{API_VERSION}"
        self._max_retries = max_retries
        self._owns_client = http_client is None
        self._client = http_client or httpx.AsyncClient(
            timeout=timeout,
            headers=self._default_headers(),
        )
        if http_client is not None:
            self._client.headers.update(self._default_headers())

    def _default_headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self._api_key}",
            "User-Agent": f"administrate-python/{SDK_VERSION}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> httpx.Response:
        import asyncio

        url = f"{self._base_url}/{path.lstrip('/')}"
        last_exc: Exception | None = None

        for attempt in range(self._max_retries + 1):
            try:
                response = await self._client.request(method, url, params=params, json=json)
            except httpx.TimeoutException as exc:
                last_exc = exc
                if attempt < self._max_retries:
                    await asyncio.sleep(self._backoff_delay(attempt))
                    continue
                raise TimeoutError(f"Request timed out: {exc}") from exc
            except httpx.ConnectError as exc:
                last_exc = exc
                if attempt < self._max_retries:
                    await asyncio.sleep(self._backoff_delay(attempt))
                    continue
                raise ConnectionError(f"Connection failed: {exc}") from exc

            if response.status_code == 429 and attempt < self._max_retries:
                retry_after = response.headers.get("Retry-After")
                delay = float(retry_after) if retry_after else self._backoff_delay(attempt)
                await asyncio.sleep(delay)
                continue

            if response.status_code >= 500 and attempt < self._max_retries:
                await asyncio.sleep(self._backoff_delay(attempt))
                continue

            _raise_for_status(response)
            return response

        if last_exc is not None:
            raise TimeoutError(f"Request failed after {self._max_retries} retries") from last_exc
        _raise_for_status(response)
        return response

    @staticmethod
    def _backoff_delay(attempt: int) -> float:
        return 0.5 * float(2**attempt)

    async def close(self) -> None:
        if self._owns_client:
            await self._client.aclose()
