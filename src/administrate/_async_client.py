from __future__ import annotations

import httpx

from administrate._constants import DEFAULT_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT
from administrate._exceptions import AdministrateError
from administrate._transport import AsyncTransport
from administrate.resources.account import AsyncAccountResource
from administrate.resources.api_tokens import AsyncApiTokensResource
from administrate.resources.clients import AsyncClientsResource
from administrate.resources.executions import AsyncExecutionsResource
from administrate.resources.instances import AsyncInstancesResource
from administrate.resources.llm_costs import AsyncLlmCostsResource
from administrate.resources.llm_projects import AsyncLlmProjectsResource
from administrate.resources.llm_providers import AsyncLlmProvidersResource
from administrate.resources.sync_runs import AsyncSyncRunsResource
from administrate.resources.users import AsyncUsersResource
from administrate.resources.webhooks import AsyncWebhooksResource
from administrate.resources.workflows import AsyncWorkflowsResource


class AsyncAdministrate:
    """Asynchronous client for the Administrate API."""

    account: AsyncAccountResource
    users: AsyncUsersResource
    webhooks: AsyncWebhooksResource
    api_tokens: AsyncApiTokensResource
    clients: AsyncClientsResource
    instances: AsyncInstancesResource
    workflows: AsyncWorkflowsResource
    executions: AsyncExecutionsResource
    sync_runs: AsyncSyncRunsResource
    llm_providers: AsyncLlmProvidersResource
    llm_projects: AsyncLlmProjectsResource
    llm_costs: AsyncLlmCostsResource

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        if not api_key:
            raise AdministrateError("api_key is required")
        if not api_key.startswith("sk_live_"):
            raise AdministrateError("api_key must start with 'sk_live_'")

        self._transport = AsyncTransport(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            http_client=http_client,
        )

        self.account = AsyncAccountResource(self._transport)
        self.users = AsyncUsersResource(self._transport)
        self.webhooks = AsyncWebhooksResource(self._transport)
        self.api_tokens = AsyncApiTokensResource(self._transport)
        self.clients = AsyncClientsResource(self._transport)
        self.instances = AsyncInstancesResource(self._transport)
        self.workflows = AsyncWorkflowsResource(self._transport)
        self.executions = AsyncExecutionsResource(self._transport)
        self.sync_runs = AsyncSyncRunsResource(self._transport)
        self.llm_providers = AsyncLlmProvidersResource(self._transport)
        self.llm_projects = AsyncLlmProjectsResource(self._transport)
        self.llm_costs = AsyncLlmCostsResource(self._transport)

    async def close(self) -> None:
        """Close the underlying HTTP client."""
        await self._transport.close()

    async def __aenter__(self) -> AsyncAdministrate:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()
