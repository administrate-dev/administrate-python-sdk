from __future__ import annotations

import httpx
import respx

from administrate import Administrate, AsyncAdministrate
from tests.conftest import paginated_response

WEBHOOK_DATA = {
    "id": "whk_123",
    "url": "https://example.com/hook",
    "description": "Test webhook",
    "events": ["user.created", "user.updated"],
    "enabled": True,
    "consecutive_failures": 0,
    "last_triggered_at": None,
    "secret": "whsec_test123",
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}


class TestWebhooksResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/webhooks").mock(
            return_value=httpx.Response(200, json=paginated_response([WEBHOOK_DATA]))
        )
        webhooks = list(client.webhooks.list())
        assert len(webhooks) == 1
        assert webhooks[0].url == "https://example.com/hook"

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/webhooks/whk_123").mock(
            return_value=httpx.Response(200, json={"data": WEBHOOK_DATA})
        )
        webhook = client.webhooks.get("whk_123")
        assert webhook.id == "whk_123"
        assert webhook.secret == "whsec_test123"

    def test_create(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/webhooks").mock(
            return_value=httpx.Response(201, json={"data": WEBHOOK_DATA, "message": "Created"})
        )
        webhook = client.webhooks.create(
            url="https://example.com/hook",
            events=["user.created", "user.updated"],
        )
        assert webhook.url == "https://example.com/hook"
        assert webhook.events == ["user.created", "user.updated"]

    def test_update(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**WEBHOOK_DATA, "enabled": False}
        mock_api.patch("/webhooks/whk_123").mock(
            return_value=httpx.Response(200, json={"data": updated})
        )
        webhook = client.webhooks.update("whk_123", enabled=False)
        assert webhook.enabled is False

    def test_delete(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.delete("/webhooks/whk_123").mock(
            return_value=httpx.Response(200, json={"message": "Deleted"})
        )
        client.webhooks.delete("whk_123")

    def test_regenerate_secret(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**WEBHOOK_DATA, "secret": "whsec_new456"}
        mock_api.post("/webhooks/whk_123/regenerate_secret").mock(
            return_value=httpx.Response(200, json={"data": updated})
        )
        webhook = client.webhooks.regenerate_secret("whk_123")
        assert webhook.secret == "whsec_new456"


class TestAsyncWebhooksResource:
    async def test_create(self, async_client: AsyncAdministrate, mock_api: respx.MockRouter):
        mock_api.post("/webhooks").mock(
            return_value=httpx.Response(201, json={"data": WEBHOOK_DATA, "message": "Created"})
        )
        webhook = await async_client.webhooks.create(
            url="https://example.com/hook", events=["user.created"]
        )
        assert webhook.url == "https://example.com/hook"
