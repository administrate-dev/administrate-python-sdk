from __future__ import annotations

import httpx
import respx

from administrate import Administrate
from tests.conftest import paginated_response

SYNC_RUN_DATA = {
    "id": "syn_123",
    "instance_id": "n8n_456",
    "instance_name": "Prod n8n",
    "sync_type": "workflows",
    "status": "completed",
    "started_at": "2025-01-15T10:00:00Z",
    "finished_at": "2025-01-15T10:00:30Z",
    "duration_seconds": 30.0,
    "records_created": 5,
    "records_updated": 10,
    "created_at": "2025-01-15T10:00:00Z",
}

HEALTH_DATA = [
    {
        "instance_id": "n8n_456",
        "instance_name": "Prod n8n",
        "client_id": "com_789",
        "client_name": "Acme Corp",
        "sync_status": "ok",
        "last_sync_error": None,
        "workflows": {
            "last_synced_at": "2025-01-15T10:00:00Z",
            "last_run": SYNC_RUN_DATA,
        },
        "executions": {
            "last_synced_at": "2025-01-15T10:00:00Z",
            "last_run": None,
        },
    }
]


class TestSyncRunsResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/sync_runs").mock(
            return_value=httpx.Response(200, json=paginated_response([SYNC_RUN_DATA]))
        )
        runs = list(client.sync_runs.list())
        assert len(runs) == 1
        assert runs[0].sync_type == "workflows"
        assert runs[0].records_created == 5

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/sync_runs/syn_123").mock(
            return_value=httpx.Response(200, json={"data": SYNC_RUN_DATA})
        )
        run = client.sync_runs.get("syn_123")
        assert run.id == "syn_123"
        assert run.status == "completed"

    def test_health(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/sync_health").mock(
            return_value=httpx.Response(200, json={"data": HEALTH_DATA})
        )
        entries = client.sync_runs.health()
        assert len(entries) == 1
        assert entries[0].instance_id == "n8n_456"
        assert entries[0].sync_status == "ok"
        assert entries[0].workflows.last_run is not None
        assert entries[0].workflows.last_run.records_created == 5
        assert entries[0].executions.last_run is None
