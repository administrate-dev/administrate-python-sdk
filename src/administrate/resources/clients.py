from __future__ import annotations

from typing import Any

from administrate._models.client import Client
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class ClientsResource(SyncResource):
    """Manage clients (companies)."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[Client]:
        """List all clients."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="clients",
            model=Client,
            params=params,
        )

    def get(self, client_id: str) -> Client:
        """Get a specific client."""
        response = self._get(f"clients/{client_id}")
        return Client.model_validate(response.json()["data"])

    def create(
        self,
        *,
        name: str,
        code: str | None = None,
        notes: str | None = None,
        timezone: str | None = None,
        contact_first_name: str | None = None,
        contact_last_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
    ) -> Client:
        """Create a new client."""
        body: dict[str, Any] = {"name": name}
        if code is not None:
            body["code"] = code
        if notes is not None:
            body["notes"] = notes
        if timezone is not None:
            body["timezone"] = timezone
        if contact_first_name is not None:
            body["contact_first_name"] = contact_first_name
        if contact_last_name is not None:
            body["contact_last_name"] = contact_last_name
        if contact_email is not None:
            body["contact_email"] = contact_email
        if contact_phone is not None:
            body["contact_phone"] = contact_phone
        response = self._post("clients", json=body)
        return Client.model_validate(response.json()["data"])

    def update(
        self,
        client_id: str,
        *,
        name: str | None = None,
        code: str | None = None,
        notes: str | None = None,
        timezone: str | None = None,
        contact_first_name: str | None = None,
        contact_last_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
    ) -> Client:
        """Update a client."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if code is not None:
            body["code"] = code
        if notes is not None:
            body["notes"] = notes
        if timezone is not None:
            body["timezone"] = timezone
        if contact_first_name is not None:
            body["contact_first_name"] = contact_first_name
        if contact_last_name is not None:
            body["contact_last_name"] = contact_last_name
        if contact_email is not None:
            body["contact_email"] = contact_email
        if contact_phone is not None:
            body["contact_phone"] = contact_phone
        response = self._patch(f"clients/{client_id}", json=body)
        return Client.model_validate(response.json()["data"])

    def delete(self, client_id: str) -> None:
        """Delete a client."""
        self._delete(f"clients/{client_id}")


class AsyncClientsResource(AsyncResource):
    """Manage clients (companies) (async)."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[Client]:
        """List all clients."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="clients",
            model=Client,
            params=params,
        )

    async def get(self, client_id: str) -> Client:
        """Get a specific client."""
        response = await self._get(f"clients/{client_id}")
        return Client.model_validate(response.json()["data"])

    async def create(
        self,
        *,
        name: str,
        code: str | None = None,
        notes: str | None = None,
        timezone: str | None = None,
        contact_first_name: str | None = None,
        contact_last_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
    ) -> Client:
        """Create a new client."""
        body: dict[str, Any] = {"name": name}
        if code is not None:
            body["code"] = code
        if notes is not None:
            body["notes"] = notes
        if timezone is not None:
            body["timezone"] = timezone
        if contact_first_name is not None:
            body["contact_first_name"] = contact_first_name
        if contact_last_name is not None:
            body["contact_last_name"] = contact_last_name
        if contact_email is not None:
            body["contact_email"] = contact_email
        if contact_phone is not None:
            body["contact_phone"] = contact_phone
        response = await self._post("clients", json=body)
        return Client.model_validate(response.json()["data"])

    async def update(
        self,
        client_id: str,
        *,
        name: str | None = None,
        code: str | None = None,
        notes: str | None = None,
        timezone: str | None = None,
        contact_first_name: str | None = None,
        contact_last_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
    ) -> Client:
        """Update a client."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if code is not None:
            body["code"] = code
        if notes is not None:
            body["notes"] = notes
        if timezone is not None:
            body["timezone"] = timezone
        if contact_first_name is not None:
            body["contact_first_name"] = contact_first_name
        if contact_last_name is not None:
            body["contact_last_name"] = contact_last_name
        if contact_email is not None:
            body["contact_email"] = contact_email
        if contact_phone is not None:
            body["contact_phone"] = contact_phone
        response = await self._patch(f"clients/{client_id}", json=body)
        return Client.model_validate(response.json()["data"])

    async def delete(self, client_id: str) -> None:
        """Delete a client."""
        await self._delete(f"clients/{client_id}")
