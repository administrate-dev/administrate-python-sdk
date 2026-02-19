from __future__ import annotations

from typing import Any

from administrate._models.llm_cost import (
    LlmCostByClient,
    LlmCostByProvider,
    LlmCostSummaryData,
    LlmCostSummaryMeta,
)
from administrate.resources._base import AsyncResource, SyncResource


class _LlmCostSummaryResponse:
    """Response wrapper for LLM cost summary."""

    def __init__(self, data: LlmCostSummaryData, meta: LlmCostSummaryMeta) -> None:
        self.data = data
        self.meta = meta


class _LlmCostByClientResponse:
    """Response wrapper for LLM costs by client."""

    def __init__(self, data: list[LlmCostByClient], meta: LlmCostSummaryMeta) -> None:
        self.data = data
        self.meta = meta


class _LlmCostByProviderResponse:
    """Response wrapper for LLM costs by provider."""

    def __init__(self, data: list[LlmCostByProvider], meta: LlmCostSummaryMeta) -> None:
        self.data = data
        self.meta = meta


def _date_params(
    start_date: str | None = None, end_date: str | None = None
) -> dict[str, Any]:
    params: dict[str, Any] = {}
    if start_date is not None:
        params["start_date"] = start_date
    if end_date is not None:
        params["end_date"] = end_date
    return params


class LlmCostsResource(SyncResource):
    """LLM cost reporting."""

    def summary(
        self,
        *,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> _LlmCostSummaryResponse:
        """Get LLM cost summary with providers, models, and daily breakdown."""
        response = self._get("llm_costs", params=_date_params(start_date, end_date))
        body = response.json()
        return _LlmCostSummaryResponse(
            data=LlmCostSummaryData.model_validate(body["data"]),
            meta=LlmCostSummaryMeta.model_validate(body["meta"]),
        )

    def by_client(
        self,
        *,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> _LlmCostByClientResponse:
        """Get LLM costs broken down by client."""
        response = self._get("llm_costs/by_client", params=_date_params(start_date, end_date))
        body = response.json()
        return _LlmCostByClientResponse(
            data=[LlmCostByClient.model_validate(item) for item in body["data"]],
            meta=LlmCostSummaryMeta.model_validate(body["meta"]),
        )

    def by_provider(
        self,
        *,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> _LlmCostByProviderResponse:
        """Get LLM costs broken down by provider."""
        response = self._get("llm_costs/by_provider", params=_date_params(start_date, end_date))
        body = response.json()
        return _LlmCostByProviderResponse(
            data=[LlmCostByProvider.model_validate(item) for item in body["data"]],
            meta=LlmCostSummaryMeta.model_validate(body["meta"]),
        )


class AsyncLlmCostsResource(AsyncResource):
    """LLM cost reporting (async)."""

    async def summary(
        self,
        *,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> _LlmCostSummaryResponse:
        """Get LLM cost summary with providers, models, and daily breakdown."""
        response = await self._get("llm_costs", params=_date_params(start_date, end_date))
        body = response.json()
        return _LlmCostSummaryResponse(
            data=LlmCostSummaryData.model_validate(body["data"]),
            meta=LlmCostSummaryMeta.model_validate(body["meta"]),
        )

    async def by_client(
        self,
        *,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> _LlmCostByClientResponse:
        """Get LLM costs broken down by client."""
        response = await self._get(
            "llm_costs/by_client", params=_date_params(start_date, end_date)
        )
        body = response.json()
        return _LlmCostByClientResponse(
            data=[LlmCostByClient.model_validate(item) for item in body["data"]],
            meta=LlmCostSummaryMeta.model_validate(body["meta"]),
        )

    async def by_provider(
        self,
        *,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> _LlmCostByProviderResponse:
        """Get LLM costs broken down by provider."""
        response = await self._get(
            "llm_costs/by_provider", params=_date_params(start_date, end_date)
        )
        body = response.json()
        return _LlmCostByProviderResponse(
            data=[LlmCostByProvider.model_validate(item) for item in body["data"]],
            meta=LlmCostSummaryMeta.model_validate(body["meta"]),
        )
