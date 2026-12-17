from application.database.mongo import orders_collection


orders_collection.create_index("customer_name")

orders_collection.create_index("status")

orders_collection.create_index(
    [("status", 1), ("_id", -1)]
)

print("MongoDB indexes created successfully.")