from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class WorkflowMetrics(BaseModel):
    model_config = ConfigDict(extra="allow")

    executions_count: int
    success_count: int
    failure_count: int
    success_rate: float | None = None
    time_saved_minutes: float | None = None


class Workflow(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    instance_id: str
    instance_name: str
    company_id: str
    company_name: str
    external_workflow_id: str | None = None
    name: str
    is_active: bool
    minutes_saved_per_success: float | None = None
    minutes_saved_per_failure: float | None = None
    metrics: WorkflowMetrics | None = None
    created_at: str
    updated_at: str
