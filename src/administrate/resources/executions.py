from __future__ import annotations

from typing import Any

from administrate._models.execution import Execution
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class ExecutionsResource(SyncResource):
    """Read-only access to workflow executions."""

    def list(
        self,
        *,
        client_id: str | None = None,
        instance_id: str | None = None,
        workflow_id: str | None = None,
        status: str | None = None,
        error_category: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        errors_only: bool | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[Execution]:
        """List all executions."""
        params: dict[str, Any] = {}
        if client_id is not None:
            params["client_id"] = client_id
        if instance_id is not None:
            params["instance_id"] = instance_id
        if workflow_id is not None:
            params["workflow_id"] = workflow_id
        if status is not None:
            params["status"] = status
        if error_category is not None:
            params["error_category"] = error_category
        if start_date is not None:
            params["start_date"] = start_date
        if end_date is not None:
            params["end_date"] = end_date
        if errors_only is not None:
            params["errors_only"] = str(errors_only).lower()
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="executions",
            model=Execution,
            params=params,
        )

    def get(self, execution_id: str) -> Execution:
        """Get a specific execution."""
        response = self._get(f"executions/{execution_id}")
        return Execution.model_validate(response.json()["data"])


class AsyncExecutionsResource(AsyncResource):
    """Read-only access to workflow executions (async)."""

    def list(
        self,
        *,
        client_id: str | None = None,
        instance_id: str | None = None,
        workflow_id: str | None = None,
        status: str | None = None,
        error_category: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        errors_only: bool | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[Execution]:
        """List all executions."""
        params: dict[str, Any] = {}
        if client_id is not None:
            params["client_id"] = client_id
        if instance_id is not None:
            params["instance_id"] = instance_id
        if workflow_id is not None:
            params["workflow_id"] = workflow_id
        if status is not None:
            params["status"] = status
        if error_category is not None:
            params["error_category"] = error_category
        if start_date is not None:
            params["start_date"] = start_date
        if end_date is not None:
            params["end_date"] = end_date
        if errors_only is not None:
            params["errors_only"] = str(errors_only).lower()
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="executions",
            model=Execution,
            params=params,
        )

    async def get(self, execution_id: str) -> Execution:
        """Get a specific execution."""
        response = await self._get(f"executions/{execution_id}")
        return Execution.model_validate(response.json()["data"])
