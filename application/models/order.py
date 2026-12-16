from typing import Literal

from pydantic import BaseModel, Field, computed_field


class OrderItem(BaseModel):
    product_name: str = Field(min_length=2, max_length=100)
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


class OrderCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    items: list[OrderItem] = Field(min_length=1)


class OrderUpdate(OrderCreate):
    status: Literal["pending", "paid", "shipped", "cancelled"]


class OrderResponse(OrderUpdate):
    id: str

    @computed_field
    @property
    def total_amount(self) -> float:
        return round(
            sum(
                item.quantity * item.unit_price
                for item in self.items
            ),
            2
        )