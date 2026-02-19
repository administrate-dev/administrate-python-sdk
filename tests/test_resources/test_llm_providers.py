from __future__ import annotations

import httpx
import respx

from administrate import Administrate
from tests.conftest import paginated_response

PROVIDER_DATA = {
    "id": "llm_123",
    "name": "OpenAI Production",
    "provider_type": "openai",
    "organization_id": "org-abc",
    "projects_count": 3,
    "sync_status": "synced",
    "last_synced_at": "2025-01-15T00:00:00Z",
    "last_sync_error": None,
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}


class TestLlmProvidersResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/llm_providers").mock(
            return_value=httpx.Response(200, json=paginated_response([PROVIDER_DATA]))
        )
        providers = list(client.llm_providers.list())
        assert len(providers) == 1
        assert providers[0].name == "OpenAI Production"

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        data_with_metrics = {
            **PROVIDER_DATA,
            "metrics": {"total_cost_cents": 5000, "total_tokens": 1000000, "total_requests": 500},
        }
        mock_api.get("/llm_providers/llm_123").mock(
            return_value=httpx.Response(200, json={"data": data_with_metrics})
        )
        provider = client.llm_providers.get("llm_123")
        assert provider.metrics is not None
        assert provider.metrics.total_cost_cents == 5000

    def test_create(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/llm_providers").mock(
            return_value=httpx.Response(201, json={"data": PROVIDER_DATA, "message": "Created"})
        )
        provider = client.llm_providers.create(
            name="OpenAI Production",
            provider_type="openai",
            api_key="sk-test123",
            organization_id="org-abc",
        )
        assert provider.provider_type == "openai"

    def test_sync(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/llm_providers/llm_123/sync").mock(
            return_value=httpx.Response(200, json={"message": "Sync started"})
        )
        result = client.llm_providers.sync("llm_123")
        assert result["message"] == "Sync started"

    def test_delete(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.delete("/llm_providers/llm_123").mock(
            return_value=httpx.Response(200, json={"message": "Deleted"})
        )
        client.llm_providers.delete("llm_123")
