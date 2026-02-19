from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class SyncRun(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    instance_id: str
    instance_name: str
    sync_type: str
    status: str
    started_at: str | None = None
    finished_at: str | None = None
    duration_seconds: float | None = None
    records_created: int
    records_updated: int
    error_message: str | None = None
    created_at: str


class SyncHealthSyncInfo(BaseModel):
    model_config = ConfigDict(extra="allow")

    last_synced_at: str | None = None
    last_run: SyncRun | None = None


class SyncHealthEntry(BaseModel):
    model_config = ConfigDict(extra="allow")

    instance_id: str
    instance_name: str
    client_id: str
    client_name: str
    sync_status: str
    last_sync_error: str | None = None
    workflows: SyncHealthSyncInfo
    executions: SyncHealthSyncInfo
