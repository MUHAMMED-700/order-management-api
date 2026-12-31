from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_products_are_public():
    response = client.get("/products-sa")
    assert response.status_code == 200


def test_customers_need_token():
    response = client.get("/customers-sa")
    assert response.status_code == 401

def test_orders_need_token():
    response = client.get("/orders-sa")
    assert response.status_code == 401