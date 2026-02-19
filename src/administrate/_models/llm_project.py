from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class LlmProject(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    external_id: str | None = None
    name: str
    client_id: str | None = None
    client_name: str | None = None
    total_cost_cents: int
    total_tokens: int
    created_at: str
    updated_at: str
