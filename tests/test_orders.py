import pytest

from fastapi.testclient import TestClient

from application.main import app
from application.database.order_repository import order_repository

client = TestClient(app)

@pytest.fixture(autouse=True)
def clean_orders():
    order_repository.clear()
    yield
    order_repository.clear()

def sample_order():
    return {
        "customer_name": "Alexandre",
        "items": [
            {
                "product_name": "Notebook",
                "quantity": 1,
                "unit_price": 3500.00
            }
        ]
    }

def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_create_order():
    response = client.post("/orders", json=sample_order())

    assert response.status_code == 201
    assert response.json()["customer_name"] == "Alexandre"
    assert response.json()["total_amount"] == 3500.00

def test_list_orders():
    client.post("/orders", json=sample_order())

    response = client.get("/orders")

    assert response.status_code == 200
    assert len(response.json()) == 1

def test_get_order():
    created = client.post("/orders", json=sample_order()).json()

    response = client.get(f"/orders/{created['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == created["id"]

def test_update_order():
    created = client.post("/orders", json=sample_order()).json()

    updated_data = {
        "customer_name": "Alexandre Moreira",
        "items": [
            {
                "product_name": "Notebook",
                "quantity": 2,
                "unit_price": 3500.00
            }
        ],
        "status": "paid"
    }

    response = client.put(
        f"/orders/{created['id']}",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["status"] == "paid"
    assert response.json()["total_amount"] == 7000.00

def test_delete_order():
    created = client.post("/orders", json=sample_order()).json()

    response = client.delete(f"/orders/{created['id']}")

    assert response.status_code == 204

    get_response = client.get(f"/orders/{created['id']}")

    assert get_response.status_code == 404

def test_order_not_found():
    response = client.get("/orders/nonexistent")

    assert response.status_code == 404

def test_invalid_order():
    invalid_data = {
        "customer_name": "A",
        "items": []
    }

    response = client.post("/orders", json=invalid_data)

    assert response.status_code == 422