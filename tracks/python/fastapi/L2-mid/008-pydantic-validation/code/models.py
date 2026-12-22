# module: request and response models
from datetime import date
from decimal import Decimal
from typing import Annotated, Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

Name = Annotated[str, Field(min_length=1, max_length=50)]


class Address(BaseModel):
    street: Name
    city: Name


class ItemIn(BaseModel):
    sku: Annotated[str, Field(pattern=r"^[A-Z]{3}-\d{3}$")]
    quantity: Annotated[int, Field(ge=1, le=100)]


class BookingIn(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    customer: Name
    address: Address
    items: Annotated[list[ItemIn], Field(min_length=1)]
    start: date
    end: date

    @field_validator("customer")
    @classmethod
    def no_digits(cls, value: str) -> str:
        if any(char.isdigit() for char in value):
            raise ValueError("tên không được chứa chữ số")
        return value.title()

    @model_validator(mode="after")
    def dates_in_order(self) -> Self:
        if self.end < self.start:
            raise ValueError("ngày kết thúc phải sau ngày bắt đầu")
        return self


class BookingOut(BaseModel):
    id: int
    customer: str
    total: Decimal
