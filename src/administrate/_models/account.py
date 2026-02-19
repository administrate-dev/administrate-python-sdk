from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict


class TokenInfo(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str
    permission: str
    expires_at: str | None = None


class AccountInfo(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    plan: str


class MeResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    token: TokenInfo
    account: AccountInfo


class Account(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    slug: str
    billing_email: str | None = None
    phone: str | None = None
    timezone: str | None = None
    logo_url: str | None = None
    plan: str
    plan_name: str
    on_trial: bool
    trial_ends_at: str | None = None
    usage: Any | None = None
    created_at: str
    updated_at: str
