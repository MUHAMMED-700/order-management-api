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

def test_register_creates_user(client):
    response = client.post("/auth/register", json={"email": "jo@mail.com", "password": "MySecret123"})
    assert response.status_code == 200
    assert response.json()["email"] == "jo@mail.com"
    assert "password" not in response.json()

def test_register_duplicate_email(client):
    data = {"email": "jo@mail.com", "password": "MySecret123"}
    client.post("/auth/register", json=data)
    response = client.post("/auth/register", json=data)
    assert response.status_code == 409

def test_login_user(client):
    data = {"email": "jo@mail.com", "password": "MySecret123"}
    client.post("/auth/register", json=data)
    response = client.post("/auth/login", json=data)
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password(client):
    data = {"email": "jo@mail.com", "password": "MySecret123"}
    client.post("/auth/register", json=data)
    wrong_password = {"email": "jo@mail.com", "password": "MySecret1233"}
    response = client.post("/auth/login", json=wrong_password)
    assert response.status_code == 401

def test_customers_with_token(client):
    data = {"email": "jo@mail.com", "password": "MySecret123"}
    client.post("/auth/register", json=data)
    login = client.post("/auth/login", json=data)
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/customers-sa", headers=headers)
    assert response.status_code == 200

def test_normal_user_cannot_delete_product(client):
    data = {"email": "jo@mail.com", "password": "MySecret123"}
    client.post("/auth/register", json=data)
    login = client.post("/auth/login", json=data)
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    response = client.delete("/products-sa/999", headers=headers)
    assert response.status_code == 403

def test_admin_can_delete_product(client, admin_headers):
    product = client.post("/products-sa", json={"name": "Mouse", "price": 200}, headers=admin_headers)
    product_id = product.json()["id"]
    response = client.delete(f"/products-sa/{product_id}", headers=admin_headers)
    assert response.status_code == 200

def test_negative_price_is_rejected(client, admin_headers):
    response = client.post("/products-sa", json={"name": "Mouse", "price": -5}, headers=admin_headers)
    assert response.status_code == 422

def test_order_for_missing_customer(client, admin_headers):
    response = client.post("/orders-sa", json={"customer_id": 999, "product_id": 1, "quantity": 1}, headers=admin_headers)
    assert response.status_code == 404

