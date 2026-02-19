from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class LlmCostSummary(BaseModel):
    model_config = ConfigDict(extra="allow")

    total_cost_cents: int
    total_tokens: int
    total_input_tokens: int
    total_output_tokens: int
    total_requests: int
    providers_count: int


class LlmCostByProvider(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    provider_type: str
    cost_cents: int
    tokens: int
    requests: int


class LlmCostModel(BaseModel):
    model_config = ConfigDict(extra="allow")

    model: str
    cost_cents: int
    tokens: int
    requests: int


class LlmCostDaily(BaseModel):
    model_config = ConfigDict(extra="allow")

    date: str
    cost_cents: int
    tokens: int


class LlmCostSummaryData(BaseModel):
    model_config = ConfigDict(extra="allow")

    summary: LlmCostSummary
    providers: list[LlmCostByProvider]
    models: list[LlmCostModel]
    daily: list[LlmCostDaily]


class LlmCostSummaryMeta(BaseModel):
    model_config = ConfigDict(extra="allow")

    start_date: str
    end_date: str


class LlmCostByClient(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    cost_cents: int
    tokens: int
