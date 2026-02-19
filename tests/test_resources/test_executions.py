from __future__ import annotations

import httpx
import respx

from administrate import Administrate
from tests.conftest import paginated_response

EXECUTION_DATA = {
    "id": "exe_123",
    "workflow_id": "wfl_456",
    "workflow_name": "Invoice Processor",
    "instance_id": "n8n_789",
    "instance_name": "Prod n8n",
    "client_id": "com_abc",
    "client_name": "Acme Corp",
    "external_execution_id": "99",
    "status": "success",
    "started_at": "2025-01-15T10:00:00Z",
    "finished_at": "2025-01-15T10:00:05Z",
    "duration_ms": 5000,
    "duration_seconds": 5.0,
    "error_category": None,
    "created_at": "2025-01-15T10:00:00Z",
}


class TestExecutionsResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/executions").mock(
            return_value=httpx.Response(200, json=paginated_response([EXECUTION_DATA]))
        )
        executions = list(client.executions.list())
        assert len(executions) == 1
        assert executions[0].status == "success"

    def test_list_with_filters(self, client: Administrate, mock_api: respx.MockRouter):
        route = mock_api.get("/executions").mock(
            return_value=httpx.Response(200, json=paginated_response([]))
        )
        list(client.executions.list(
            client_id="com_abc",
            status="error",
            errors_only=True,
        ))
        url = str(route.calls[0].request.url)
        assert "client_id=com_abc" in url
        assert "status=error" in url
        assert "errors_only=true" in url

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        data_with_details = {
            **EXECUTION_DATA,
            "status": "error",
            "error_category": "timeout",
            "error_message": "Execution timed out",
            "error_payload": {"node": "HTTP Request"},
        }
        mock_api.get("/executions/exe_123").mock(
            return_value=httpx.Response(200, json={"data": data_with_details})
        )
        execution = client.executions.get("exe_123")
        assert execution.error_message == "Execution timed out"
        assert execution.error_payload == {"node": "HTTP Request"}
