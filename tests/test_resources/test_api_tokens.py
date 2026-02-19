from __future__ import annotations

import httpx
import respx

from administrate import Administrate
from tests.conftest import paginated_response

TOKEN_DATA = {
    "id": "tok_123",
    "name": "Production Token",
    "permission": "read",
    "permission_label": "Read Only",
    "token_hint": "sk_live_...xyz",
    "ip_allowlist": [],
    "last_used_at": "2025-01-15T00:00:00Z",
    "expires_at": None,
    "revoked": False,
    "active": True,
    "created_by": {"id": "usr_abc", "name": "John"},
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-01T00:00:00Z",
}


class TestApiTokensResource:
    def test_list(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/api_tokens").mock(
            return_value=httpx.Response(200, json=paginated_response([TOKEN_DATA]))
        )
        tokens = list(client.api_tokens.list())
        assert len(tokens) == 1
        assert tokens[0].name == "Production Token"

    def test_get(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/api_tokens/tok_123").mock(
            return_value=httpx.Response(200, json={"data": TOKEN_DATA})
        )
        token = client.api_tokens.get("tok_123")
        assert token.id == "tok_123"
        assert token.active is True
        assert token.created_by.name == "John"

    def test_create(self, client: Administrate, mock_api: respx.MockRouter):
        data_with_token = {**TOKEN_DATA, "token": "sk_live_newtoken123"}
        mock_api.post("/api_tokens").mock(
            return_value=httpx.Response(201, json={"data": data_with_token, "message": "Created"})
        )
        token = client.api_tokens.create(name="Production Token", permission="read")
        assert token.token == "sk_live_newtoken123"

    def test_update(self, client: Administrate, mock_api: respx.MockRouter):
        updated = {**TOKEN_DATA, "name": "Renamed Token"}
        mock_api.patch("/api_tokens/tok_123").mock(
            return_value=httpx.Response(200, json={"data": updated})
        )
        token = client.api_tokens.update("tok_123", name="Renamed Token")
        assert token.name == "Renamed Token"

    def test_delete(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.delete("/api_tokens/tok_123").mock(
            return_value=httpx.Response(200, json={"message": "Revoked"})
        )
        client.api_tokens.delete("tok_123")
