from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class ClientMetrics(BaseModel):
    model_config = ConfigDict(extra="allow")

    executions_count: int
    success_rate: float | None = None
    failure_count: int
    time_saved_minutes: float | None = None


class Client(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    code: str | None = None
    notes: str | None = None
    timezone: str | None = None
    effective_timezone: str | None = None
    contact_first_name: str | None = None
    contact_last_name: str | None = None
    contact_email: str | None = None
    contact_phone: str | None = None
    n8n_instances_count: int
    metrics: ClientMetrics | None = None
    created_at: str
    updated_at: str
