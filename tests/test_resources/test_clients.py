from __future__ import annotations

import httpx
import pytest
import respx

from administrate import Administrate, NotFoundError
from tests.conftest import paginated_response

CLIENT_DATA = {
    "id": "com_123",
    "name": "Acme Corp",
    "code": "ACME",
    "notes": "Test client",
    "timezone": "US/Eastern",
    "effective_timezone": "US/Eastern",
    "contact_first_name": "Jane",
    "contact_last_name": "Doe",
    "contact_email": "jane@acme.com",
    "contact_phone": None,
    "n8n_instances_count": 2,
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}


class TestClientsResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/clients").mock(
            return_value=httpx.Response(200, json=paginated_response([CLIENT_DATA]))
        )
        clients = list(client.clients.list())
        assert len(clients) == 1
        assert clients[0].name == "Acme Corp"
        assert clients[0].n8n_instances_count == 2

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        data_with_metrics = {
            **CLIENT_DATA,
            "metrics": {
                "executions_count": 150,
                "success_rate": 0.95,
                "failure_count": 8,
                "time_saved_minutes": 320.5,
            },
        }
        mock_api.get("/clients/com_123").mock(
            return_value=httpx.Response(200, json={"data": data_with_metrics})
        )
        c = client.clients.get("com_123")
        assert c.id == "com_123"
        assert c.metrics is not None
        assert c.metrics.executions_count == 150
        assert c.metrics.success_rate == 0.95

    def test_create(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.post("/clients").mock(
            return_value=httpx.Response(201, json={"data": CLIENT_DATA, "message": "Created"})
        )
        c = client.clients.create(name="Acme Corp", code="ACME")
        assert c.name == "Acme Corp"
        assert c.code == "ACME"

    def test_update(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**CLIENT_DATA, "name": "Acme Inc"}
        mock_api.patch("/clients/com_123").mock(
            return_value=httpx.Response(200, json={"data": updated})
        )
        c = client.clients.update("com_123", name="Acme Inc")
        assert c.name == "Acme Inc"

    def test_delete(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.delete("/clients/com_123").mock(
            return_value=httpx.Response(200, json={"message": "Deleted"})
        )
        client.clients.delete("com_123")

    def test_not_found(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/clients/com_999").mock(
            return_value=httpx.Response(404, json={"error": "Company not found"})
        )
        with pytest.raises(NotFoundError):
            client.clients.get("com_999")
