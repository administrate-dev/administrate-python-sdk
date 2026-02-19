from __future__ import annotations

from collections.abc import Iterator
from typing import Any, Generic, TypeVar

from pydantic import BaseModel

from administrate._models.pagination import PaginationMeta
from administrate._transport import AsyncTransport, Transport

T = TypeVar("T", bound=BaseModel)


class SyncPage(Generic[T]):
    """A single page of results."""

    data: list[T]
    meta: PaginationMeta

    def __init__(self, data: list[T], meta: PaginationMeta) -> None:
        self.data = data
        self.meta = meta

    def __iter__(self) -> Iterator[T]:
        return iter(self.data)

    def __len__(self) -> int:
        return len(self.data)

    @property
    def has_more(self) -> bool:
        return self.meta.has_more


class AsyncPage(Generic[T]):
    """A single page of results (async)."""

    data: list[T]
    meta: PaginationMeta

    def __init__(self, data: list[T], meta: PaginationMeta) -> None:
        self.data = data
        self.meta = meta

    def __iter__(self) -> Iterator[T]:
        return iter(self.data)

    def __len__(self) -> int:
        return len(self.data)

    @property
    def has_more(self) -> bool:
        return self.meta.has_more


class SyncCursorIterator(Generic[T]):
    """Auto-paginating iterator for sync list endpoints."""

    def __init__(
        self,
        *,
        transport: Transport,
        path: str,
        model: type[T],
        params: dict[str, Any] | None = None,
    ) -> None:
        self._transport = transport
        self._path = path
        self._model = model
        self._params = dict(params) if params else {}
        self._current_page: SyncPage[T] | None = None
        self._page_num = self._params.get("page", 1)

    def _fetch_page(self) -> SyncPage[T]:
        params = {**self._params, "page": self._page_num}
        response = self._transport.request("GET", self._path, params=params)
        body = response.json()
        data = [self._model.model_validate(item) for item in body["data"]]
        meta = PaginationMeta.model_validate(body["meta"])
        return SyncPage(data=data, meta=meta)

    def first_page(self) -> SyncPage[T]:
        """Fetch and return only the first page."""
        self._page_num = self._params.get("page", 1)
        return self._fetch_page()

    def __iter__(self) -> Iterator[T]:
        self._page_num = self._params.get("page", 1)
        while True:
            page = self._fetch_page()
            yield from page.data
            if not page.has_more:
                break
            self._page_num += 1


class AsyncCursorIterator(Generic[T]):
    """Auto-paginating iterator for async list endpoints."""

    def __init__(
        self,
        *,
        transport: AsyncTransport,
        path: str,
        model: type[T],
        params: dict[str, Any] | None = None,
    ) -> None:
        self._transport = transport
        self._path = path
        self._model = model
        self._params = dict(params) if params else {}
        self._page_num = self._params.get("page", 1)

    async def _fetch_page(self) -> AsyncPage[T]:
        params = {**self._params, "page": self._page_num}
        response = await self._transport.request("GET", self._path, params=params)
        body = response.json()
        data = [self._model.model_validate(item) for item in body["data"]]
        meta = PaginationMeta.model_validate(body["meta"])
        return AsyncPage(data=data, meta=meta)

    async def first_page(self) -> AsyncPage[T]:
        """Fetch and return only the first page."""
        self._page_num = self._params.get("page", 1)
        return await self._fetch_page()

    def __aiter__(self) -> AsyncCursorIterator[T]:
        self._page_num = self._params.get("page", 1)
        self._exhausted = False
        self._buffer: list[T] = []
        self._buffer_index = 0
        return self

    async def __anext__(self) -> T:
        if self._buffer_index < len(self._buffer):
            item = self._buffer[self._buffer_index]
            self._buffer_index += 1
            return item

        if self._exhausted:
            raise StopAsyncIteration

        page = await self._fetch_page()
        if not page.data:
            raise StopAsyncIteration

        self._buffer = page.data
        self._buffer_index = 1

        if not page.has_more:
            self._exhausted = True
        else:
            self._page_num += 1

        return self._buffer[0]
