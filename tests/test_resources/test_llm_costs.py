from __future__ import annotations

import httpx
import respx

from administrate import Administrate

SUMMARY_RESPONSE = {
    "data": {
        "summary": {
            "total_cost_cents": 10000,
            "total_tokens": 5000000,
            "total_input_tokens": 3000000,
            "total_output_tokens": 2000000,
            "total_requests": 2500,
            "providers_count": 2,
        },
        "providers": [
            {
                "id": "llm_1",
                "name": "OpenAI",
                "provider_type": "openai",
                "cost_cents": 7000,
                "tokens": 3500000,
                "requests": 1500,
            }
        ],
        "models": [
            {
                "model": "gpt-4",
                "cost_cents": 5000,
                "tokens": 2000000,
                "requests": 1000,
            }
        ],
        "daily": [
            {
                "date": "2025-01-15",
                "cost_cents": 1500,
                "tokens": 700000,
            }
        ],
    },
    "meta": {
        "start_date": "2025-01-08T00:00:00Z",
        "end_date": "2025-01-15T00:00:00Z",
    },
}

BY_CLIENT_RESPONSE = {
    "data": [
        {"id": "com_123", "name": "Acme Corp", "cost_cents": 5000, "tokens": 2500000},
        {"id": "com_456", "name": "Beta Inc", "cost_cents": 3000, "tokens": 1500000},
    ],
    "meta": {
        "start_date": "2025-01-08T00:00:00Z",
        "end_date": "2025-01-15T00:00:00Z",
    },
}

BY_PROVIDER_RESPONSE = {
    "data": [
        {
            "id": "llm_1",
            "name": "OpenAI",
            "provider_type": "openai",
            "cost_cents": 7000,
            "tokens": 3500000,
            "requests": 1500,
        }
    ],
    "meta": {
        "start_date": "2025-01-08T00:00:00Z",
        "end_date": "2025-01-15T00:00:00Z",
    },
}


class TestLlmCostsResource:
    def test_summary(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/llm_costs").mock(
            return_value=httpx.Response(200, json=SUMMARY_RESPONSE)
        )
        result = client.llm_costs.summary()
        assert result.data.summary.total_cost_cents == 10000
        assert len(result.data.providers) == 1
        assert len(result.data.models) == 1
        assert len(result.data.daily) == 1
        assert result.meta.start_date == "2025-01-08T00:00:00Z"

    def test_summary_with_date_range(self, client: Administrate, mock_api: respx.MockRouter):
        route = mock_api.get("/llm_costs").mock(
            return_value=httpx.Response(200, json=SUMMARY_RESPONSE)
        )
        client.llm_costs.summary(start_date="2025-01-01", end_date="2025-01-31")
        url = str(route.calls[0].request.url)
        assert "start_date=2025-01-01" in url
        assert "end_date=2025-01-31" in url

    def test_by_client(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/llm_costs/by_client").mock(
            return_value=httpx.Response(200, json=BY_CLIENT_RESPONSE)
        )
        result = client.llm_costs.by_client()
        assert len(result.data) == 2
        assert result.data[0].name == "Acme Corp"
        assert result.data[0].cost_cents == 5000

    def test_by_provider(self, client: Administrate, mock_api: respx.MockRouter):
        mock_api.get("/llm_costs/by_provider").mock(
            return_value=httpx.Response(200, json=BY_PROVIDER_RESPONSE)
        )
        result = client.llm_costs.by_provider()
        assert len(result.data) == 1
        assert result.data[0].provider_type == "openai"
