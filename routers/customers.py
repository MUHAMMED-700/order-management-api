from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from security import get_current_user_id, require_admin


from database import get_session
from models import Customer, User
from schemas import CustomerCreate

router = APIRouter(
    prefix="/customers-sa",
    tags=["customers"],
    dependencies=[Depends(get_current_user_id)],
)


@router.get("")
def get_customers_sa(session: Session = Depends(get_session), user_id: int = Depends(get_current_user_id)):
    customers = session.scalars(select(Customer).order_by(Customer.id)).all()
    return [{"id": c.id, "name": c.name, "email": c.email} for c in customers]


@router.get("/{customer_id}")
def get_customer_sa(customer_id: int, session: Session = Depends(get_session)):
    customer = session.get(Customer, customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"id": customer.id, "name": customer.name, "email": customer.email}


@router.post("")
def post_customers_sa(customer: CustomerCreate, session: Session = Depends(get_session), user_id: int = Depends(get_current_user_id)):
    new_customer = Customer(name=customer.name, email=customer.email)
    session.add(new_customer)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")
    return {"message": "Customer created", "id": new_customer.id, "name": new_customer.name, "email": new_customer.email}


@router.put("/{customer_id}")
def update_customer_sa(customer_id: int, customer: CustomerCreate, session: Session = Depends(get_session), user_id: int = Depends(get_current_user_id)):
    db_customer = session.get(Customer, customer_id)
    if db_customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    db_customer.name = customer.name
    db_customer.email = customer.email
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")
    return {"message": "Customer updated", "id": customer_id, "name": db_customer.name, "email": db_customer.email}


@router.delete("/{customer_id}")
def delete_customer_sa(customer_id: int, session: Session = Depends(get_session), admin: User = Depends(require_admin)):
    customer = session.get(Customer, customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    session.delete(customer)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Customer has orders and cannot be deleted")
    return {"message": "Customer deleted", "id": customer_id}