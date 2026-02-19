from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class PaginationMeta(BaseModel):
    model_config = ConfigDict(extra="allow")

    page: int
    per_page: int
    total: int
    total_pages: int
    has_more: bool
