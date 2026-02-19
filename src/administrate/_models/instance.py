from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class InstanceMetrics(BaseModel):
    model_config = ConfigDict(extra="allow")

    executions_count: int
    success_rate: float | None = None


class Instance(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    service_type: str
    company_id: str
    company_name: str
    name: str
    base_url: str
    workflows_count: int
    sync_status: str
    last_synced_at: str | None = None
    last_workflows_synced_at: str | None = None
    last_executions_synced_at: str | None = None
    last_sync_error: str | None = None
    metrics: InstanceMetrics | None = None
    created_at: str
    updated_at: str
