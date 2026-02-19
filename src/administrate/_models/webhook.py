from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class Webhook(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    url: str
    description: str | None = None
    events: list[str]
    enabled: bool
    consecutive_failures: int
    last_triggered_at: str | None = None
    secret: str | None = None
    created_at: str
    updated_at: str
