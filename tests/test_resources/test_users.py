from __future__ import annotations

import httpx
import respx

from administrate import Administrate, AsyncAdministrate
from tests.conftest import paginated_response

USER_DATA = {
    "id": "usr_abc123",
    "email": "john@test.com",
    "name": "John Doe",
    "first_name": "John",
    "last_name": "Doe",
    "phone": None,
    "timezone": "UTC",
    "avatar_url": None,
    "role": "admin",
    "joined_at": "2025-01-01T00:00:00Z",
}

INVITATION_DATA = {
    "id": 1,
    "email": "new@test.com",
    "role": "member",
    "expires_at": "2025-02-01T00:00:00Z",
    "created_at": "2025-01-01T00:00:00Z",
}


class TestUsersResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/users").mock(
            return_value=httpx.Response(200, json=paginated_response([USER_DATA]))
        )
        users = list(client.users.list())
        assert len(users) == 1
        assert users[0].id == "usr_abc123"
        assert users[0].email == "john@test.com"

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/users/usr_abc123").mock(
            return_value=httpx.Response(200, json={"data": USER_DATA})
        )
        user = client.users.get("usr_abc123")
        assert user.name == "John Doe"
        assert user.role == "admin"

    def test_invite(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/users/invite").mock(
            return_value=httpx.Response(
                201,
                json={
                    "data": INVITATION_DATA,
                    "message": "Invitation sent",
                },
            )
        )
        invitation = client.users.invite(email="new@test.com", role="member")
        assert invitation.email == "new@test.com"
        assert invitation.role == "member"

    def test_update(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**USER_DATA, "role": "member"}
        mock_api.patch("/users/usr_abc123").mock(
            return_value=httpx.Response(200, json={"data": updated})
        )
        user = client.users.update("usr_abc123", role="member")
        assert user.role == "member"

    def test_delete(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.delete("/users/usr_abc123").mock(
            return_value=httpx.Response(200, json={"message": "User removed"})
        )
        client.users.delete("usr_abc123")


class TestAsyncUsersResource:
    async def test_get(self, async_client: AsyncAdministrate, mock_api: respx.MockRouter):
        mock_api.get("/users/usr_abc123").mock(
            return_value=httpx.Response(200, json={"data": USER_DATA})
        )
        user = await async_client.users.get("usr_abc123")
        assert user.name == "John Doe"

    async def test_invite(self, async_client: AsyncAdministrate, mock_api: respx.MockRouter):
        mock_api.post("/users/invite").mock(
            return_value=httpx.Response(201, json={"data": INVITATION_DATA, "message": "OK"})
        )
        invitation = await async_client.users.invite(email="new@test.com")
        assert invitation.email == "new@test.com"
