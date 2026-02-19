from __future__ import annotations

from typing import Any

from administrate._models.llm_project import LlmProject
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class LlmProjectsResource(SyncResource):
    """Manage LLM projects (nested under providers)."""

    def list(
        self,
        provider_id: str,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[LlmProject]:
        """List all projects for an LLM provider."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path=f"llm_providers/{provider_id}/llm_projects",
            model=LlmProject,
            params=params,
        )

    def update(
        self,
        provider_id: str,
        project_id: str,
        *,
        client_id: str | None = None,
    ) -> LlmProject:
        """Update an LLM project (assign to a client)."""
        body: dict[str, Any] = {}
        if client_id is not None:
            body["client_id"] = client_id
        response = self._patch(f"llm_providers/{provider_id}/llm_projects/{project_id}", json=body)
        return LlmProject.model_validate(response.json()["data"])


class AsyncLlmProjectsResource(AsyncResource):
    """Manage LLM projects (nested under providers) (async)."""

    def list(
        self,
        provider_id: str,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[LlmProject]:
        """List all projects for an LLM provider."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path=f"llm_providers/{provider_id}/llm_projects",
            model=LlmProject,
            params=params,
        )

    async def update(
        self,
        provider_id: str,
        project_id: str,
        *,
        client_id: str | None = None,
    ) -> LlmProject:
        """Update an LLM project (assign to a client)."""
        body: dict[str, Any] = {}
        if client_id is not None:
            body["client_id"] = client_id
        response = await self._patch(
            f"llm_providers/{provider_id}/llm_projects/{project_id}", json=body
        )
        return LlmProject.model_validate(response.json()["data"])
