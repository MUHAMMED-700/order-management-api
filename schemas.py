from pydantic import BaseModel, Field


class CustomerCreate(BaseModel):
    name: str
    email: str


class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

class OrderCreate(BaseModel):
    customer_id: int
    product_id: int
    quantity: int = Field(gt=0)