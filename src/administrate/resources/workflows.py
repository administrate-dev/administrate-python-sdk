from __future__ import annotations

from typing import Any

from administrate._models.workflow import Workflow
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class WorkflowsResource(SyncResource):
    """Manage workflows."""

    def list(
        self,
        *,
        client_id: str | None = None,
        instance_id: str | None = None,
        active: bool | None = None,
        search: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[Workflow]:
        """List all workflows."""
        params: dict[str, Any] = {}
        if client_id is not None:
            params["company_id"] = client_id
        if instance_id is not None:
            params["instance_id"] = instance_id
        if active is not None:
            params["active"] = str(active).lower()
        if search is not None:
            params["search"] = search
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="workflows",
            model=Workflow,
            params=params,
        )

    def get(self, workflow_id: str) -> Workflow:
        """Get a specific workflow."""
        response = self._get(f"workflows/{workflow_id}")
        return Workflow.model_validate(response.json()["data"])

    def update(
        self,
        workflow_id: str,
        *,
        minutes_saved_per_success: float | None = None,
        minutes_saved_per_failure: float | None = None,
    ) -> Workflow:
        """Update a workflow's time-saved settings."""
        body: dict[str, Any] = {}
        if minutes_saved_per_success is not None:
            body["minutes_saved_per_success"] = minutes_saved_per_success
        if minutes_saved_per_failure is not None:
            body["minutes_saved_per_failure"] = minutes_saved_per_failure
        response = self._patch(f"workflows/{workflow_id}", json=body)
        return Workflow.model_validate(response.json()["data"])


class AsyncWorkflowsResource(AsyncResource):
    """Manage workflows (async)."""

    def list(
        self,
        *,
        client_id: str | None = None,
        instance_id: str | None = None,
        active: bool | None = None,
        search: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[Workflow]:
        """List all workflows."""
        params: dict[str, Any] = {}
        if client_id is not None:
            params["company_id"] = client_id
        if instance_id is not None:
            params["instance_id"] = instance_id
        if active is not None:
            params["active"] = str(active).lower()
        if search is not None:
            params["search"] = search
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="workflows",
            model=Workflow,
            params=params,
        )

    async def get(self, workflow_id: str) -> Workflow:
        """Get a specific workflow."""
        response = await self._get(f"workflows/{workflow_id}")
        return Workflow.model_validate(response.json()["data"])

    async def update(
        self,
        workflow_id: str,
        *,
        minutes_saved_per_success: float | None = None,
        minutes_saved_per_failure: float | None = None,
    ) -> Workflow:
        """Update a workflow's time-saved settings."""
        body: dict[str, Any] = {}
        if minutes_saved_per_success is not None:
            body["minutes_saved_per_success"] = minutes_saved_per_success
        if minutes_saved_per_failure is not None:
            body["minutes_saved_per_failure"] = minutes_saved_per_failure
        response = await self._patch(f"workflows/{workflow_id}", json=body)
        return Workflow.model_validate(response.json()["data"])
