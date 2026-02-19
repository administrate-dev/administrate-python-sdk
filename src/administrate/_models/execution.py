from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict


class Execution(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    workflow_id: str
    workflow_name: str
    instance_id: str
    instance_name: str
    client_id: str
    client_name: str
    external_execution_id: str | None = None
    status: str
    started_at: str | None = None
    finished_at: str | None = None
    duration_ms: int | None = None
    duration_seconds: float | None = None
    error_category: str | None = None
    error_message: str | None = None
    error_payload: Any | None = None
    created_at: str
