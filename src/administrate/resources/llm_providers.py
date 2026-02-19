from __future__ import annotations

from typing import Any

from administrate._models.llm_provider import LlmProvider
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class LlmProvidersResource(SyncResource):
    """Manage LLM providers."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[LlmProvider]:
        """List all LLM providers."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="llm_providers",
            model=LlmProvider,
            params=params,
        )

    def get(self, provider_id: str) -> LlmProvider:
        """Get a specific LLM provider."""
        response = self._get(f"llm_providers/{provider_id}")
        return LlmProvider.model_validate(response.json()["data"])

    def create(
        self,
        *,
        name: str,
        provider_type: str,
        api_key: str,
        organization_id: str | None = None,
        config: dict[str, Any] | None = None,
    ) -> LlmProvider:
        """Create a new LLM provider."""
        body: dict[str, Any] = {
            "name": name,
            "provider_type": provider_type,
            "api_key": api_key,
        }
        if organization_id is not None:
            body["organization_id"] = organization_id
        if config is not None:
            body["config"] = config
        response = self._post("llm_providers", json=body)
        return LlmProvider.model_validate(response.json()["data"])

    def update(
        self,
        provider_id: str,
        *,
        name: str | None = None,
        api_key: str | None = None,
        organization_id: str | None = None,
        config: dict[str, Any] | None = None,
    ) -> LlmProvider:
        """Update an LLM provider."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if api_key is not None:
            body["api_key"] = api_key
        if organization_id is not None:
            body["organization_id"] = organization_id
        if config is not None:
            body["config"] = config
        response = self._patch(f"llm_providers/{provider_id}", json=body)
        return LlmProvider.model_validate(response.json()["data"])

    def delete(self, provider_id: str) -> None:
        """Delete an LLM provider."""
        self._delete(f"llm_providers/{provider_id}")

    def sync(self, provider_id: str) -> dict[str, Any]:
        """Trigger a sync for the LLM provider."""
        response = self._post(f"llm_providers/{provider_id}/sync")
        return response.json()  # type: ignore[no-any-return]


class AsyncLlmProvidersResource(AsyncResource):
    """Manage LLM providers (async)."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[LlmProvider]:
        """List all LLM providers."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="llm_providers",
            model=LlmProvider,
            params=params,
        )

    async def get(self, provider_id: str) -> LlmProvider:
        """Get a specific LLM provider."""
        response = await self._get(f"llm_providers/{provider_id}")
        return LlmProvider.model_validate(response.json()["data"])

    async def create(
        self,
        *,
        name: str,
        provider_type: str,
        api_key: str,
        organization_id: str | None = None,
        config: dict[str, Any] | None = None,
    ) -> LlmProvider:
        """Create a new LLM provider."""
        body: dict[str, Any] = {
            "name": name,
            "provider_type": provider_type,
            "api_key": api_key,
        }
        if organization_id is not None:
            body["organization_id"] = organization_id
        if config is not None:
            body["config"] = config
        response = await self._post("llm_providers", json=body)
        return LlmProvider.model_validate(response.json()["data"])

    async def update(
        self,
        provider_id: str,
        *,
        name: str | None = None,
        api_key: str | None = None,
        organization_id: str | None = None,
        config: dict[str, Any] | None = None,
    ) -> LlmProvider:
        """Update an LLM provider."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if api_key is not None:
            body["api_key"] = api_key
        if organization_id is not None:
            body["organization_id"] = organization_id
        if config is not None:
            body["config"] = config
        response = await self._patch(f"llm_providers/{provider_id}", json=body)
        return LlmProvider.model_validate(response.json()["data"])

    async def delete(self, provider_id: str) -> None:
        """Delete an LLM provider."""
        await self._delete(f"llm_providers/{provider_id}")

    async def sync(self, provider_id: str) -> dict[str, Any]:
        """Trigger a sync for the LLM provider."""
        response = await self._post(f"llm_providers/{provider_id}/sync")
        return response.json()  # type: ignore[no-any-return]
