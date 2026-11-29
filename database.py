import os
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, Session

url = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password=os.getenv("DB_PASSWORD"),
    host="localhost",
    database="Learning_sql",
)
engine = create_engine(url)


class Base(DeclarativeBase):
    pass


def get_session():
    with Session(engine) as session:
        yield session