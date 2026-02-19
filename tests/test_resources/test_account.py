from __future__ import annotations

import httpx
import respx

from administrate import Administrate, AsyncAdministrate

ACCOUNT_DATA = {
    "id": "acc_123",
    "name": "Test Account",
    "slug": "test-account",
    "billing_email": "billing@test.com",
    "phone": None,
    "timezone": "UTC",
    "logo_url": None,
    "plan": "pro",
    "plan_name": "Pro",
    "on_trial": False,
    "trial_ends_at": None,
    "usage": {},
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}

ME_DATA = {
    "token": {"name": "My Token", "permission": "read", "expires_at": None},
    "account": {"id": "acc_123", "name": "Test Account", "plan": "pro"},
}


class TestAccountResource:
    def test_me(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/me").mock(return_value=httpx.Response(200, json=ME_DATA))
        me = client.account.me()
        assert me.token.name == "My Token"
        assert me.account.id == "acc_123"

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/account").mock(
            return_value=httpx.Response(200, json={"data": ACCOUNT_DATA})
        )
        account = client.account.get()
        assert account.id == "acc_123"
        assert account.plan == "pro"
        assert account.on_trial is False

    def test_update(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**ACCOUNT_DATA, "name": "Updated Name"}
        mock_api.patch("/account").mock(
            return_value=httpx.Response(200, json={"data": updated, "message": "Account updated"})
        )
        account = client.account.update(name="Updated Name")
        assert account.name == "Updated Name"


class TestAsyncAccountResource:
    async def test_me(self, async_client: AsyncAdministrate, mock_api: respx.MockRouter):
        mock_api.get("/me").mock(return_value=httpx.Response(200, json=ME_DATA))
        me = await async_client.account.me()
        assert me.token.name == "My Token"

    async def test_get(self, async_client: AsyncAdministrate, mock_api: respx.MockRouter):
        mock_api.get("/account").mock(
            return_value=httpx.Response(200, json={"data": ACCOUNT_DATA})
        )
        account = await async_client.account.get()
        assert account.id == "acc_123"
