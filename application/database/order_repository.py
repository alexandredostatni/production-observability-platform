from bson import ObjectId
from bson.errors import InvalidId

from application.database.mongo import orders_collection

from application.models.order import (
    OrderCreate,
    OrderResponse,
    OrderUpdate
)


class OrderRepository:

    def __init__(self, collection):
        self.collection = collection

    def _to_response(self, document):

        if document is None:
            return None

        data = {
            key: value
            for key, value in document.items()
            if key != "_id"
        }

        data["id"] = str(document["_id"])

        return OrderResponse(**data)

    def create(self, order: OrderCreate):

        result = self.collection.insert_one(
            order.model_dump()
        )

        return self.get_by_id(str(result.inserted_id))

    def get_all(self):

        documents = self.collection.find().sort("_id", -1)

        return [
            self._to_response(document)
            for document in documents
        ]

    def get_by_id(self, order_id: str):

        try:
            object_id = ObjectId(order_id)
        except (InvalidId, TypeError):
            return None

        document = self.collection.find_one(
            {"_id": object_id}
        )

        return self._to_response(document)

    def update(self, order_id: str, order: OrderUpdate):

        try:
            object_id = ObjectId(order_id)
        except (InvalidId, TypeError):
            return None

        result = self.collection.update_one(
            {"_id": object_id},
            {"$set": order.model_dump()}
        )

        if result.matched_count == 0:
            return None

        return self.get_by_id(order_id)

    def delete(self, order_id: str):

        try:
            object_id = ObjectId(order_id)
        except (InvalidId, TypeError):
            return False

        result = self.collection.delete_one(
            {"_id": object_id}
        )

        return result.deleted_count == 1


order_repository = OrderRepository(orders_collection)
