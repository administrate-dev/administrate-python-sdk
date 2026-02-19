from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class User(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    email: str
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    phone: str | None = None
    timezone: str | None = None
    avatar_url: str | None = None
    role: str
    joined_at: str


class Invitation(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: int
    email: str
    role: str
    expires_at: str
    created_at: str
