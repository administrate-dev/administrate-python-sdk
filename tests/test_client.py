from __future__ import annotations

import pytest

from administrate import Administrate, AdministrateError, AsyncAdministrate


class TestAdministrate:
    def test_requires_api_key(self):
        with pytest.raises(AdministrateError, match="api_key is required"):
            Administrate(api_key="")

    def test_validates_api_key_prefix(self):
        with pytest.raises(AdministrateError, match="must start with 'sk_live_'"):
            Administrate(api_key="bad_key_123")

    def test_accepts_valid_api_key(self):
        client = Administrate(api_key="sk_live_test123")
        assert client is not None
        client.close()

    def test_context_manager(self):
        with Administrate(api_key="sk_live_test123") as client:
            assert client is not None

    def test_has_resource_namespaces(self):
        client = Administrate(api_key="sk_live_test123")
        assert hasattr(client, "account")
        assert hasattr(client, "users")
        assert hasattr(client, "webhooks")
        assert hasattr(client, "api_tokens")
        assert hasattr(client, "clients")
        assert hasattr(client, "instances")
        assert hasattr(client, "workflows")
        assert hasattr(client, "executions")
        assert hasattr(client, "sync_runs")
        assert hasattr(client, "llm_providers")
        assert hasattr(client, "llm_projects")
        assert hasattr(client, "llm_costs")
        client.close()


class TestAsyncAdministrate:
    def test_requires_api_key(self):
        with pytest.raises(AdministrateError, match="api_key is required"):
            AsyncAdministrate(api_key="")

    def test_validates_api_key_prefix(self):
        with pytest.raises(AdministrateError, match="must start with 'sk_live_'"):
            AsyncAdministrate(api_key="bad_key_123")

    async def test_async_context_manager(self):
        async with AsyncAdministrate(api_key="sk_live_test123") as client:
            assert client is not None
