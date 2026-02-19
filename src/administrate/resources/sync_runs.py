from __future__ import annotations

import builtins
from typing import Any

from administrate._models.sync_run import SyncHealthEntry, SyncRun
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class SyncRunsResource(SyncResource):
    """Read-only access to sync runs and sync health."""

    def list(
        self,
        *,
        instance_id: str | None = None,
        client_id: str | None = None,
        sync_type: str | None = None,
        status: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[SyncRun]:
        """List all sync runs."""
        params: dict[str, Any] = {}
        if instance_id is not None:
            params["instance_id"] = instance_id
        if client_id is not None:
            params["client_id"] = client_id
        if sync_type is not None:
            params["sync_type"] = sync_type
        if status is not None:
            params["status"] = status
        if start_date is not None:
            params["start_date"] = start_date
        if end_date is not None:
            params["end_date"] = end_date
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="sync_runs",
            model=SyncRun,
            params=params,
        )

    def get(self, sync_run_id: str) -> SyncRun:
        """Get a specific sync run."""
        response = self._get(f"sync_runs/{sync_run_id}")
        return SyncRun.model_validate(response.json()["data"])

    def health(self) -> builtins.list[SyncHealthEntry]:
        """Get sync health summary for all instances."""
        response = self._get("sync_health")
        return [SyncHealthEntry.model_validate(item) for item in response.json()["data"]]


class AsyncSyncRunsResource(AsyncResource):
    """Read-only access to sync runs and sync health (async)."""

    def list(
        self,
        *,
        instance_id: str | None = None,
        client_id: str | None = None,
        sync_type: str | None = None,
        status: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[SyncRun]:
        """List all sync runs."""
        params: dict[str, Any] = {}
        if instance_id is not None:
            params["instance_id"] = instance_id
        if client_id is not None:
            params["client_id"] = client_id
        if sync_type is not None:
            params["sync_type"] = sync_type
        if status is not None:
            params["status"] = status
        if start_date is not None:
            params["start_date"] = start_date
        if end_date is not None:
            params["end_date"] = end_date
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="sync_runs",
            model=SyncRun,
            params=params,
        )

    async def get(self, sync_run_id: str) -> SyncRun:
        """Get a specific sync run."""
        response = await self._get(f"sync_runs/{sync_run_id}")
        return SyncRun.model_validate(response.json()["data"])

    async def health(self) -> builtins.list[SyncHealthEntry]:
        """Get sync health summary for all instances."""
        response = await self._get("sync_health")
        return [SyncHealthEntry.model_validate(item) for item in response.json()["data"]]
