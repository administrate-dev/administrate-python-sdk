from __future__ import annotations

import httpx
import respx

from administrate import Administrate
from tests.conftest import paginated_response

INSTANCE_DATA = {
    "id": "n8n_123",
    "service_type": "n8n",
    "company_id": "com_456",
    "company_name": "Acme Corp",
    "name": "Production n8n",
    "base_url": "https://n8n.acme.com",
    "workflows_count": 15,
    "sync_status": "ok",
    "last_synced_at": "2025-01-15T00:00:00Z",
    "last_workflows_synced_at": "2025-01-15T00:00:00Z",
    "last_executions_synced_at": "2025-01-15T00:00:00Z",
    "last_sync_error": None,
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}


class TestInstancesResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/instances").mock(
            return_value=httpx.Response(200, json=paginated_response([INSTANCE_DATA]))
        )
        instances = list(client.instances.list())
        assert len(instances) == 1
        assert instances[0].name == "Production n8n"

    def test_list_with_client_id_translates_to_company_id(
        self, client: Administrate, mock_api: respx.MockRouter,
    ):
        route = mock_api.get("/instances").mock(
            return_value=httpx.Response(200, json=paginated_response([INSTANCE_DATA]))
        )
        list(client.instances.list(client_id="com_456"))
        assert "company_id=com_456" in str(route.calls[0].request.url)

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        data_with_metrics = {
            **INSTANCE_DATA,
            "metrics": {"executions_count": 100, "success_rate": 0.98},
        }
        mock_api.get("/instances/n8n_123").mock(
            return_value=httpx.Response(200, json={"data": data_with_metrics})
        )
        instance = client.instances.get("n8n_123")
        assert instance.id == "n8n_123"
        assert instance.metrics is not None
        assert instance.metrics.success_rate == 0.98

    def test_create(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/instances").mock(
            return_value=httpx.Response(
                201,
                json={"data": INSTANCE_DATA, "message": "Created"},
            )
        )
        instance = client.instances.create(
            client_id="com_456", name="Production n8n",
            base_url="https://n8n.acme.com", api_key="n8n_key_123"
        )
        assert instance.name == "Production n8n"

    def test_sync(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/instances/n8n_123/sync").mock(
            return_value=httpx.Response(
                200,
                json={"message": "Sync job queued", "sync_type": "all"},
            )
        )
        result = client.instances.sync("n8n_123")
        assert result["message"] == "Sync job queued"

    def test_sync_all(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/instances/sync_all").mock(
            return_value=httpx.Response(
                200,
                json={
                    "message": "Sync jobs queued",
                    "instances_count": 3,
                    "sync_type": "all",
                },
            )
        )
        result = client.instances.sync_all(sync_type="workflows")
        assert result["instances_count"] == 3

    def test_delete(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.delete("/instances/n8n_123").mock(
            return_value=httpx.Response(200, json={"message": "Deleted"})
        )
        client.instances.delete("n8n_123")
