def test_products_start_empty(client):
    response = client.get("/products-sa")
    assert response.status_code == 200
    assert response.json() == []


def test_customers_need_token(client):
    response = client.get("/customers-sa")
    assert response.status_code == 401


def test_orders_need_token(client):
    response = client.get("/orders-sa")
    assert response.status_code == 401