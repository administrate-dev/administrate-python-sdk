from __future__ import annotations

import httpx
import respx

from administrate import Administrate
from tests.conftest import paginated_response

PROJECT_DATA = {
    "id": "prj_123",
    "external_id": "proj_ext_456",
    "name": "Customer Portal",
    "client_id": "com_789",
    "client_name": "Acme Corp",
    "total_cost_cents": 1500,
    "total_tokens": 500000,
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}


class TestLlmProjectsResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/llm_providers/llm_123/llm_projects").mock(
            return_value=httpx.Response(200, json=paginated_response([PROJECT_DATA]))
        )
        projects = list(client.llm_projects.list("llm_123"))
        assert len(projects) == 1
        assert projects[0].name == "Customer Portal"
        assert projects[0].total_cost_cents == 1500

    def test_update(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**PROJECT_DATA, "client_id": "com_new"}
        mock_api.patch("/llm_providers/llm_123/llm_projects/prj_123").mock(
            return_value=httpx.Response(200, json={"data": updated})
        )
        project = client.llm_projects.update("llm_123", "prj_123", client_id="com_new")
        assert project.client_id == "com_new"
