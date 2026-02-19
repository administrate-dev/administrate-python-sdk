from __future__ import annotations

import builtins
from typing import Any

from administrate._models.webhook import Webhook
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class WebhooksResource(SyncResource):
    """Manage webhooks."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[Webhook]:
        """List all webhooks."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="webhooks",
            model=Webhook,
            params=params,
        )

    def get(self, webhook_id: str) -> Webhook:
        """Get a specific webhook."""
        response = self._get(f"webhooks/{webhook_id}")
        return Webhook.model_validate(response.json()["data"])

    def create(
        self,
        *,
        url: str,
        events: builtins.list[str],
        description: str | None = None,
        enabled: bool | None = None,
    ) -> Webhook:
        """Create a new webhook."""
        body: dict[str, Any] = {"url": url, "events": events}
        if description is not None:
            body["description"] = description
        if enabled is not None:
            body["enabled"] = enabled
        response = self._post("webhooks", json=body)
        return Webhook.model_validate(response.json()["data"])

    def update(
        self,
        webhook_id: str,
        *,
        url: str | None = None,
        events: builtins.list[str] | None = None,
        description: str | None = None,
        enabled: bool | None = None,
    ) -> Webhook:
        """Update a webhook."""
        body: dict[str, Any] = {}
        if url is not None:
            body["url"] = url
        if events is not None:
            body["events"] = events
        if description is not None:
            body["description"] = description
        if enabled is not None:
            body["enabled"] = enabled
        response = self._patch(f"webhooks/{webhook_id}", json=body)
        return Webhook.model_validate(response.json()["data"])

    def delete(self, webhook_id: str) -> None:
        """Delete a webhook."""
        self._delete(f"webhooks/{webhook_id}")

    def regenerate_secret(self, webhook_id: str) -> Webhook:
        """Regenerate the webhook signing secret."""
        response = self._post(f"webhooks/{webhook_id}/regenerate_secret")
        return Webhook.model_validate(response.json()["data"])


class AsyncWebhooksResource(AsyncResource):
    """Manage webhooks (async)."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[Webhook]:
        """List all webhooks."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="webhooks",
            model=Webhook,
            params=params,
        )

    async def get(self, webhook_id: str) -> Webhook:
        """Get a specific webhook."""
        response = await self._get(f"webhooks/{webhook_id}")
        return Webhook.model_validate(response.json()["data"])

    async def create(
        self,
        *,
        url: str,
        events: builtins.list[str],
        description: str | None = None,
        enabled: bool | None = None,
    ) -> Webhook:
        """Create a new webhook."""
        body: dict[str, Any] = {"url": url, "events": events}
        if description is not None:
            body["description"] = description
        if enabled is not None:
            body["enabled"] = enabled
        response = await self._post("webhooks", json=body)
        return Webhook.model_validate(response.json()["data"])

    async def update(
        self,
        webhook_id: str,
        *,
        url: str | None = None,
        events: builtins.list[str] | None = None,
        description: str | None = None,
        enabled: bool | None = None,
    ) -> Webhook:
        """Update a webhook."""
        body: dict[str, Any] = {}
        if url is not None:
            body["url"] = url
        if events is not None:
            body["events"] = events
        if description is not None:
            body["description"] = description
        if enabled is not None:
            body["enabled"] = enabled
        response = await self._patch(f"webhooks/{webhook_id}", json=body)
        return Webhook.model_validate(response.json()["data"])

    async def delete(self, webhook_id: str) -> None:
        """Delete a webhook."""
        await self._delete(f"webhooks/{webhook_id}")

    async def regenerate_secret(self, webhook_id: str) -> Webhook:
        """Regenerate the webhook signing secret."""
        response = await self._post(f"webhooks/{webhook_id}/regenerate_secret")
        return Webhook.model_validate(response.json()["data"])
