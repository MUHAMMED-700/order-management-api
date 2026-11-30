from pydantic import BaseModel, Field, field_validator


class CustomerCreate(BaseModel):
    name: str
    email: str

    @field_validator("email")
    @classmethod
    def clean_email(cls, value: str) -> str:
        value = value.strip().lower()
        if not value.isascii():
            raise ValueError("Email must use English letters only")
        return value


class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

class OrderCreate(BaseModel):
    customer_id: int
    product_id: int
    quantity: int = Field(gt=0)

class UserCreate(BaseModel):
    email: str
    password: str = Field(min_length=6, max_length=72)

    @field_validator("email")
    @classmethod
    def clean_email(cls, value: str) -> str:
                value = value.strip().lower()
                if not value.isascii():
                    raise ValueError("Email must use English letters only")
                return value