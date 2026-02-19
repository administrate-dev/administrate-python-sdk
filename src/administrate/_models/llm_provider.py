from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class LlmProviderMetrics(BaseModel):
    model_config = ConfigDict(extra="allow")

    total_cost_cents: int
    total_tokens: int
    total_requests: int


class LlmProvider(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    provider_type: str
    organization_id: str | None = None
    projects_count: int
    sync_status: str | None = None
    last_synced_at: str | None = None
    last_sync_error: str | None = None
    metrics: LlmProviderMetrics | None = None
    created_at: str
    updated_at: str
