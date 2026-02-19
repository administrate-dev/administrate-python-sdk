from __future__ import annotations

from typing import Any

import httpx

from administrate._transport import AsyncTransport, Transport


class SyncResource:
    """Base class for synchronous API resources."""

    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def _get(self, path: str, *, params: dict[str, Any] | None = None) -> httpx.Response:
        return self._transport.request("GET", path, params=params)

    def _post(
        self, path: str, *, json: dict[str, Any] | None = None, params: dict[str, Any] | None = None
    ) -> httpx.Response:
        return self._transport.request("POST", path, json=json, params=params)

    def _patch(self, path: str, *, json: dict[str, Any] | None = None) -> httpx.Response:
        return self._transport.request("PATCH", path, json=json)

    def _delete(self, path: str) -> httpx.Response:
        return self._transport.request("DELETE", path)


class AsyncResource:
    """Base class for asynchronous API resources."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def _get(self, path: str, *, params: dict[str, Any] | None = None) -> httpx.Response:
        return await self._transport.request("GET", path, params=params)

    async def _post(
        self, path: str, *, json: dict[str, Any] | None = None, params: dict[str, Any] | None = None
    ) -> httpx.Response:
        return await self._transport.request("POST", path, json=json, params=params)

    async def _patch(self, path: str, *, json: dict[str, Any] | None = None) -> httpx.Response:
        return await self._transport.request("PATCH", path, json=json)

    async def _delete(self, path: str) -> httpx.Response:
        return await self._transport.request("DELETE", path)
