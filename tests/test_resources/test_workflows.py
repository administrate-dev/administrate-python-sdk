from __future__ import annotations

import httpx
import respx

from administrate import Administrate
from tests.conftest import paginated_response

WORKFLOW_DATA = {
    "id": "wfl_123",
    "instance_id": "n8n_456",
    "instance_name": "Prod n8n",
    "company_id": "com_789",
    "company_name": "Acme Corp",
    "external_workflow_id": "42",
    "name": "Invoice Processor",
    "is_active": True,
    "minutes_saved_per_success": 5.0,
    "minutes_saved_per_failure": 2.0,
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}


class TestWorkflowsResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/workflows").mock(
            return_value=httpx.Response(200, json=paginated_response([WORKFLOW_DATA]))
        )
        workflows = list(client.workflows.list())
        assert len(workflows) == 1
        assert workflows[0].name == "Invoice Processor"

    def test_list_with_client_id_translates(self, client: Administrate, mock_api: respx.MockRouter):
        route = mock_api.get("/workflows").mock(
            return_value=httpx.Response(200, json=paginated_response([WORKFLOW_DATA]))
        )
        list(client.workflows.list(client_id="com_789"))
        assert "company_id=com_789" in str(route.calls[0].request.url)

    def test_list_with_active_filter(self, client: Administrate, mock_api: respx.MockRouter):
        route = mock_api.get("/workflows").mock(
            return_value=httpx.Response(200, json=paginated_response([WORKFLOW_DATA]))
        )
        list(client.workflows.list(active=True))
        assert "active=true" in str(route.calls[0].request.url)

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        data_with_metrics = {
            **WORKFLOW_DATA,
            "metrics": {
                "executions_count": 200,
                "success_count": 190,
                "failure_count": 10,
                "success_rate": 0.95,
                "time_saved_minutes": 950.0,
            },
        }
        mock_api.get("/workflows/wfl_123").mock(
            return_value=httpx.Response(200, json={"data": data_with_metrics})
        )
        workflow = client.workflows.get("wfl_123")
        assert workflow.id == "wfl_123"
        assert workflow.metrics is not None
        assert workflow.metrics.success_rate == 0.95

    def test_update(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**WORKFLOW_DATA, "minutes_saved_per_success": 10.0}
        mock_api.patch("/workflows/wfl_123").mock(
            return_value=httpx.Response(200, json={"data": updated})
        )
        workflow = client.workflows.update("wfl_123", minutes_saved_per_success=10.0)
        assert workflow.minutes_saved_per_success == 10.0
