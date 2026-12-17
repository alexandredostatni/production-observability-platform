import os

import pytest

from pymongo import MongoClient
from fastapi.testclient import TestClient

from application.main import app
from application.api import routes
from application.database.order_repository import OrderRepository


@pytest.fixture(scope="session")
def test_collection():

    client = MongoClient(
        os.environ["MONGODB_URI"],
        serverSelectionTimeoutMS=5000
    )

    database = client["production_observability_test"]

    collection = database["orders"]

    yield collection

    client.drop_database("production_observability_test")
    client.close()


@pytest.fixture(autouse=True)
def setup_repository(test_collection):

    test_collection.delete_many({})

    routes.order_repository = OrderRepository(test_collection)

    yield

    test_collection.delete_many({})


client = TestClient(app)