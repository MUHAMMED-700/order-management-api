from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from models import Order, Customer, Product
from security import get_current_user_id

from database import get_session
from models import Order, Customer, Product
from schemas import OrderCreate

router = APIRouter(prefix="/orders-sa", tags=["orders"], dependencies=[Depends(get_current_user_id)])

@router.get("")
def get_orders_sa(session: Session = Depends(get_session)):
    orders = session.scalars(select(Order).order_by(Order.id)).all()
    return [
        {"id": o.id, "customer_id": o.customer_id, "product_id": o.product_id, "quantity": o.quantity}
        for o in orders
    ]

@router.get("/details")
def get_orders_details(session: Session = Depends(get_session)):
    stmt = (
        select(
            Order.id,
            Customer.name.label("customer"),
            Product.name.label("product"),
            Order.quantity,
        )
        .join(Customer, Order.customer_id == Customer.id)
        .join(Product, Order.product_id == Product.id)
        .order_by(Order.id)
    )
    rows = session.execute(stmt).all()
    return [{"id": r.id, "customer": r.customer, "product": r.product, "quantity": r.quantity} for r in rows]


@router.post("")
def post_order_sa(order: OrderCreate, session: Session = Depends(get_session)):
    new_order = Order(
        customer_id=order.customer_id,
        product_id=order.product_id,
        quantity=order.quantity,
    )
    session.add(new_order)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=404, detail="Customer or product not found")
    return {"message": "Order created", "id": new_order.id}