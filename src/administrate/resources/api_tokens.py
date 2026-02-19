from __future__ import annotations

import builtins
from typing import Any

from administrate._models.api_token import ApiToken
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class ApiTokensResource(SyncResource):
    """Manage API tokens."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[ApiToken]:
        """List all API tokens."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="api_tokens",
            model=ApiToken,
            params=params,
        )

    def get(self, token_id: str) -> ApiToken:
        """Get a specific API token."""
        response = self._get(f"api_tokens/{token_id}")
        return ApiToken.model_validate(response.json()["data"])

    def create(
        self,
        *,
        name: str,
        permission: str | None = None,
        ip_allowlist: builtins.list[str] | None = None,
        expires_in: str | None = None,
    ) -> ApiToken:
        """Create a new API token."""
        body: dict[str, Any] = {"name": name}
        if permission is not None:
            body["permission"] = permission
        if ip_allowlist is not None:
            body["ip_allowlist"] = ip_allowlist
        if expires_in is not None:
            body["expires_in"] = expires_in
        response = self._post("api_tokens", json=body)
        return ApiToken.model_validate(response.json()["data"])

    def update(
        self,
        token_id: str,
        *,
        name: str | None = None,
        ip_allowlist: builtins.list[str] | None = None,
    ) -> ApiToken:
        """Update an API token."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if ip_allowlist is not None:
            body["ip_allowlist"] = ip_allowlist
        response = self._patch(f"api_tokens/{token_id}", json=body)
        return ApiToken.model_validate(response.json()["data"])

    def delete(self, token_id: str) -> None:
        """Revoke an API token."""
        self._delete(f"api_tokens/{token_id}")


class AsyncApiTokensResource(AsyncResource):
    """Manage API tokens (async)."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[ApiToken]:
        """List all API tokens."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="api_tokens",
            model=ApiToken,
            params=params,
        )

    async def get(self, token_id: str) -> ApiToken:
        """Get a specific API token."""
        response = await self._get(f"api_tokens/{token_id}")
        return ApiToken.model_validate(response.json()["data"])

    async def create(
        self,
        *,
        name: str,
        permission: str | None = None,
        ip_allowlist: builtins.list[str] | None = None,
        expires_in: str | None = None,
    ) -> ApiToken:
        """Create a new API token."""
        body: dict[str, Any] = {"name": name}
        if permission is not None:
            body["permission"] = permission
        if ip_allowlist is not None:
            body["ip_allowlist"] = ip_allowlist
        if expires_in is not None:
            body["expires_in"] = expires_in
        response = await self._post("api_tokens", json=body)
        return ApiToken.model_validate(response.json()["data"])

    async def update(
        self,
        token_id: str,
        *,
        name: str | None = None,
        ip_allowlist: builtins.list[str] | None = None,
    ) -> ApiToken:
        """Update an API token."""
        body: dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if ip_allowlist is not None:
            body["ip_allowlist"] = ip_allowlist
        response = await self._patch(f"api_tokens/{token_id}", json=body)
        return ApiToken.model_validate(response.json()["data"])

    async def delete(self, token_id: str) -> None:
        """Revoke an API token."""
        await self._delete(f"api_tokens/{token_id}")
