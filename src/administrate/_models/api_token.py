from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class ApiTokenCreatedBy(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str | None = None


class ApiToken(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    permission: str
    permission_label: str
    token_hint: str
    ip_allowlist: list[str]
    last_used_at: str | None = None
    expires_at: str | None = None
    revoked: bool
    active: bool
    created_by: ApiTokenCreatedBy
    token: str | None = None
    created_at: str
    updated_at: str
