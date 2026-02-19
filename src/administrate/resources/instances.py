from __future__ import annotations

from typing import Any

from administrate._models.instance import Instance
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class InstancesResource(SyncResource):
    """Manage automation instances."""

    def list(
        self,
        *,
        client_id: str | None = None,
        service_type: str | None = None,
        sync_status: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[Instance]:
        """List all instances."""
        params: dict[str, Any] = {}
        if client_id is not None:
            params["company_id"] = client_id
        if service_type is not None:
            params["service_type"] = service_type
        if sync_status is not None:
            params["sync_status"] = sync_status
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="instances",
            model=Instance,
            params=params,
        )

    def get(self, instance_id: str) -> Instance:
        """Get a specific instance."""
        response = self._get(f"instances/{instance_id}")
        return Instance.model_validate(response.json()["data"])

    def create(
        self,
        *,
        client_id: str,
        name: str,
        base_url: str,
        api_key: str,
        service_type: str | None = None,
    ) -> Instance:
        """Create a new instance."""
        body: dict[str, Any] = {
            "company_id": client_id,
            "name": name,
            "base_url": base_url,
            "api_key": api_key,
        }
        if service_type is not None:
            body["service_type"] = service_type
        response = self._post("instances", json=body)
        return Instance.model_validate(response.json()["data"])

    def update(
        self,
        instance_id: str,
        *,
        name: str | None = None,
        base_url: str | None = None,
        api_key: str | None = None,
        service_type: str | None = None,
    ) -> Instance:
        """Update an instance."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if base_url is not None:
            body["base_url"] = base_url
        if api_key is not None:
            body["api_key"] = api_key
        if service_type is not None:
            body["service_type"] = service_type
        response = self._patch(f"instances/{instance_id}", json=body)
        return Instance.model_validate(response.json()["data"])

    def delete(self, instance_id: str) -> None:
        """Delete an instance."""
        self._delete(f"instances/{instance_id}")

    def sync(self, instance_id: str, *, sync_type: str | None = None) -> dict[str, Any]:
        """Trigger a sync for the instance."""
        body: dict[str, Any] = {}
        if sync_type is not None:
            body["sync_type"] = sync_type
        response = self._post(f"instances/{instance_id}/sync", json=body)
        return response.json()  # type: ignore[no-any-return]

    def sync_all(
        self,
        *,
        sync_type: str | None = None,
        client_id: str | None = None,
        service_type: str | None = None,
    ) -> dict[str, Any]:
        """Trigger a sync for all instances."""
        body: dict[str, Any] = {}
        if sync_type is not None:
            body["sync_type"] = sync_type
        if client_id is not None:
            body["company_id"] = client_id
        if service_type is not None:
            body["service_type"] = service_type
        response = self._post("instances/sync_all", json=body)
        return response.json()  # type: ignore[no-any-return]


class AsyncInstancesResource(AsyncResource):
    """Manage automation instances (async)."""

    def list(
        self,
        *,
        client_id: str | None = None,
        service_type: str | None = None,
        sync_status: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[Instance]:
        """List all instances."""
        params: dict[str, Any] = {}
        if client_id is not None:
            params["company_id"] = client_id
        if service_type is not None:
            params["service_type"] = service_type
        if sync_status is not None:
            params["sync_status"] = sync_status
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="instances",
            model=Instance,
            params=params,
        )

    async def get(self, instance_id: str) -> Instance:
        """Get a specific instance."""
        response = await self._get(f"instances/{instance_id}")
        return Instance.model_validate(response.json()["data"])

    async def create(
        self,
        *,
        client_id: str,
        name: str,
        base_url: str,
        api_key: str,
        service_type: str | None = None,
    ) -> Instance:
        """Create a new instance."""
        body: dict[str, Any] = {
            "company_id": client_id,
            "name": name,
            "base_url": base_url,
            "api_key": api_key,
        }
        if service_type is not None:
            body["service_type"] = service_type
        response = await self._post("instances", json=body)
        return Instance.model_validate(response.json()["data"])

    async def update(
        self,
        instance_id: str,
        *,
        name: str | None = None,
        base_url: str | None = None,
        api_key: str | None = None,
        service_type: str | None = None,
    ) -> Instance:
        """Update an instance."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if base_url is not None:
            body["base_url"] = base_url
        if api_key is not None:
            body["api_key"] = api_key
        if service_type is not None:
            body["service_type"] = service_type
        response = await self._patch(f"instances/{instance_id}", json=body)
        return Instance.model_validate(response.json()["data"])

    async def delete(self, instance_id: str) -> None:
        """Delete an instance."""
        await self._delete(f"instances/{instance_id}")

    async def sync(self, instance_id: str, *, sync_type: str | None = None) -> dict[str, Any]:
        """Trigger a sync for the instance."""
        body: dict[str, Any] = {}
        if sync_type is not None:
            body["sync_type"] = sync_type
        response = await self._post(f"instances/{instance_id}/sync", json=body)
        return response.json()  # type: ignore[no-any-return]

    async def sync_all(
        self,
        *,
        sync_type: str | None = None,
        client_id: str | None = None,
        service_type: str | None = None,
    ) -> dict[str, Any]:
        """Trigger a sync for all instances."""
        body: dict[str, Any] = {}
        if sync_type is not None:
            body["sync_type"] = sync_type
        if client_id is not None:
            body["company_id"] = client_id
        if service_type is not None:
            body["service_type"] = service_type
        response = await self._post("instances/sync_all", json=body)
        return response.json()  # type: ignore[no-any-return]
