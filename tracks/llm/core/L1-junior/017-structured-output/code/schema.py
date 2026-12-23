from typing import Literal

from pydantic import BaseModel, Field


class Ticket(BaseModel):
    category: Literal["shipping", "return", "other"]
    priority: int = Field(ge=1, le=5)
    order_id: str | None  # tin nhắn không có mã đơn thì null, đừng bắt mô hình bịa
