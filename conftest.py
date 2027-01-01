import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from models import User

from database import Base, get_session, url
from main import app

test_engine = create_engine(url.set(database="orders_test"))


def get_test_session():
    with Session(test_engine) as session:
        yield session


app.dependency_overrides[get_session] = get_test_session


@pytest.fixture
def client():
    Base.metadata.drop_all(test_engine)
    Base.metadata.create_all(test_engine)
    return TestClient(app)

@pytest.fixture
def admin_headers(client):
    data = {"email": "admin@mail.com", "password": "MySecret123"}
    client.post("/auth/register", json=data)                      

    with Session(test_engine) as session:                      
        user = session.scalars(select(User).where(User.email == "admin@mail.com")).first()
        user.role = "admin"
        session.commit()

    login = client.post("/auth/login", json=data)
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}