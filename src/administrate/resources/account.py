from __future__ import annotations

from administrate._models.account import Account, MeResponse
from administrate.resources._base import AsyncResource, SyncResource


class AccountResource(SyncResource):
    """Manage the current account."""

    def me(self) -> MeResponse:
        """Get information about the current API token and account."""
        response = self._get("me")
        return MeResponse.model_validate(response.json())

    def get(self) -> Account:
        """Get the current account details."""
        response = self._get("account")
        return Account.model_validate(response.json()["data"])

    def update(
        self,
        *,
        name: str | None = None,
        billing_email: str | None = None,
        timezone: str | None = None,
    ) -> Account:
        """Update the current account."""
        body: dict[str, str] = {}
        if name is not None:
            body["name"] = name
        if billing_email is not None:
            body["billing_email"] = billing_email
        if timezone is not None:
            body["timezone"] = timezone
        response = self._patch("account", json=body)
        return Account.model_validate(response.json()["data"])


class AsyncAccountResource(AsyncResource):
    """Manage the current account (async)."""

    async def me(self) -> MeResponse:
        """Get information about the current API token and account."""
        response = await self._get("me")
        return MeResponse.model_validate(response.json())

    async def get(self) -> Account:
        """Get the current account details."""
        response = await self._get("account")
        return Account.model_validate(response.json()["data"])

    async def update(
        self,
        *,
        name: str | None = None,
        billing_email: str | None = None,
        timezone: str | None = None,
    ) -> Account:
        """Update the current account."""
        body: dict[str, str] = {}
        if name is not None:
            body["name"] = name
        if billing_email is not None:
            body["billing_email"] = billing_email
        if timezone is not None:
            body["timezone"] = timezone
        response = await self._patch("account", json=body)
        return Account.model_validate(response.json()["data"])
