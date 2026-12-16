from application.models.order import (
    OrderCreate,
    OrderResponse,
    OrderUpdate
)


class OrderRepository:

    def __init__(self):
        self.orders: dict[str, OrderResponse] = {}

    def create(self, order: OrderCreate) -> OrderResponse:
        import uuid

        order_data = order.model_dump()

        order_response = OrderResponse(
            id=str(uuid.uuid4()),
            status="pending",
            **order_data
        )

        self.orders[order_response.id] = order_response

        return order_response

    def get_all(self) -> list[OrderResponse]:
        return list(self.orders.values())

    def get_by_id(self, order_id: str):
        return self.orders.get(order_id)

    def update(
        self,
        order_id: str,
        order: OrderUpdate
    ):
        if order_id not in self.orders:
            return None

        updated_order = OrderResponse(
            id=order_id,
            **order.model_dump()
        )

        self.orders[order_id] = updated_order

        return updated_order

    def delete(self, order_id: str) -> bool:
        if order_id not in self.orders:
            return False

        del self.orders[order_id]

        return True

    def clear(self):
        self.orders.clear()


order_repository = OrderRepository()