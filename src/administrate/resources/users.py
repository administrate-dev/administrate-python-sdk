from __future__ import annotations

from typing import Any

from administrate._models.user import Invitation, User
from administrate._pagination import AsyncCursorIterator, SyncCursorIterator
from administrate.resources._base import AsyncResource, SyncResource


class UsersResource(SyncResource):
    """Manage team members."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> SyncCursorIterator[User]:
        """List all users in the account."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return SyncCursorIterator(
            transport=self._transport,
            path="users",
            model=User,
            params=params,
        )

    def get(self, user_id: str) -> User:
        """Get a specific user."""
        response = self._get(f"users/{user_id}")
        return User.model_validate(response.json()["data"])

    def invite(self, *, email: str, role: str | None = None) -> Invitation:
        """Invite a new user to the account."""
        body: dict[str, str] = {"email": email}
        if role is not None:
            body["role"] = role
        response = self._post("users/invite", json=body)
        return Invitation.model_validate(response.json()["data"])

    def update(self, user_id: str, *, role: str) -> User:
        """Update a user's role."""
        response = self._patch(f"users/{user_id}", json={"role": role})
        return User.model_validate(response.json()["data"])

    def delete(self, user_id: str) -> None:
        """Remove a user from the account."""
        self._delete(f"users/{user_id}")


class AsyncUsersResource(AsyncResource):
    """Manage team members (async)."""

    def list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> AsyncCursorIterator[User]:
        """List all users in the account."""
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page
        return AsyncCursorIterator(
            transport=self._transport,
            path="users",
            model=User,
            params=params,
        )

    async def get(self, user_id: str) -> User:
        """Get a specific user."""
        response = await self._get(f"users/{user_id}")
        return User.model_validate(response.json()["data"])

    async def invite(self, *, email: str, role: str | None = None) -> Invitation:
        """Invite a new user to the account."""
        body: dict[str, str] = {"email": email}
        if role is not None:
            body["role"] = role
        response = await self._post("users/invite", json=body)
        return Invitation.model_validate(response.json()["data"])

    async def update(self, user_id: str, *, role: str) -> User:
        """Update a user's role."""
        response = await self._patch(f"users/{user_id}", json={"role": role})
        return User.model_validate(response.json()["data"])

    async def delete(self, user_id: str) -> None:
        """Remove a user from the account."""
        await self._delete(f"users/{user_id}")
