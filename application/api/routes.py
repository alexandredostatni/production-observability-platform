from fastapi import APIRouter, HTTPException, Response, status

from application.models.order import (
    OrderCreate,
    OrderResponse,
    OrderUpdate
)

from application.database.order_repository import order_repository


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post(
    "",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED
)
def create_order(order: OrderCreate):
    return order_repository.create(order)


@router.get(
    "",
    response_model=list[OrderResponse]
)
def list_orders():
    return order_repository.get_all()


@router.get(
    "/{order_id}",
    response_model=OrderResponse
)
def get_order(order_id: str):
    order = order_repository.get_by_id(order_id)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


@router.put(
    "/{order_id}",
    response_model=OrderResponse
)
def update_order(order_id: str, order: OrderUpdate):
    updated_order = order_repository.update(order_id, order)

    if not updated_order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return updated_order


@router.delete(
    "/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_order(order_id: str):
    deleted = order_repository.delete(order_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)