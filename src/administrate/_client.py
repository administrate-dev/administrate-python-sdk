from __future__ import annotations

import httpx

from administrate._constants import DEFAULT_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT
from administrate._exceptions import AdministrateError
from administrate._transport import Transport
from administrate.resources.account import AccountResource
from administrate.resources.api_tokens import ApiTokensResource
from administrate.resources.clients import ClientsResource
from administrate.resources.executions import ExecutionsResource
from administrate.resources.instances import InstancesResource
from administrate.resources.llm_costs import LlmCostsResource
from administrate.resources.llm_projects import LlmProjectsResource
from administrate.resources.llm_providers import LlmProvidersResource
from administrate.resources.sync_runs import SyncRunsResource
from administrate.resources.users import UsersResource
from administrate.resources.webhooks import WebhooksResource
from administrate.resources.workflows import WorkflowsResource


class Administrate:
    """Synchronous client for the Administrate API."""

    account: AccountResource
    users: UsersResource
    webhooks: WebhooksResource
    api_tokens: ApiTokensResource
    clients: ClientsResource
    instances: InstancesResource
    workflows: WorkflowsResource
    executions: ExecutionsResource
    sync_runs: SyncRunsResource
    llm_providers: LlmProvidersResource
    llm_projects: LlmProjectsResource
    llm_costs: LlmCostsResource

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: httpx.Client | None = None,
    ) -> None:
        if not api_key:
            raise AdministrateError("api_key is required")
        if not api_key.startswith("sk_live_"):
            raise AdministrateError("api_key must start with 'sk_live_'")

        self._transport = Transport(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            http_client=http_client,
        )

        self.account = AccountResource(self._transport)
        self.users = UsersResource(self._transport)
        self.webhooks = WebhooksResource(self._transport)
        self.api_tokens = ApiTokensResource(self._transport)
        self.clients = ClientsResource(self._transport)
        self.instances = InstancesResource(self._transport)
        self.workflows = WorkflowsResource(self._transport)
        self.executions = ExecutionsResource(self._transport)
        self.sync_runs = SyncRunsResource(self._transport)
        self.llm_providers = LlmProvidersResource(self._transport)
        self.llm_projects = LlmProjectsResource(self._transport)
        self.llm_costs = LlmCostsResource(self._transport)

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._transport.close()

    def __enter__(self) -> Administrate:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
