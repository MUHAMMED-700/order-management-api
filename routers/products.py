from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from security import get_current_user_id, require_admin

from database import get_session
from models import Product, User
from schemas import ProductCreate

router = APIRouter(prefix="/products-sa", tags=["products"])


@router.get("")
def get_products_sa(session: Session = Depends(get_session)):
    products = session.scalars(select(Product).order_by(Product.id)).all()
    return[{"id": p.id, "name": p.name, "price": p.price} for p in products]

@router.get("/{product_id}")
def get_product_sa(product_id: int, session: Session = Depends(get_session)):
    product = session.get(Product, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="product not found")
    return {"id": product.id, "name": product.name, "price": product.price}

@router.post("")
def post_product_sa(product: ProductCreate, session: Session = Depends(get_session), admin: User = Depends(require_admin)):
    new_product = Product(name=product.name, price=product.price)
    session.add(new_product)
    session.commit()
    return {"message": "Product created", "id": new_product.id, "name": new_product.name, "email": new_product.price}
    
@router.put("/{product_id}")
def update_product_sa(product_id: int, product: ProductCreate, session: Session = Depends(get_session), admin: User = Depends(require_admin)):
    db_product = session.get(Product, product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    db_product.name = product.name
    db_product.price = product.price
    session.commit()
    return {"message": "Product updated", "id": product_id, "name": db_product.name, "email": db_product.price}

@router.delete("/{product_id}")
def delete_product_sa(product_id: int, session: Session = Depends(get_session), admin: User = Depends(require_admin)):
    product = session.get(Product, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    session.delete(product)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Product has orders and cannot be deleted")
    return {"message": "Product deleted", "id": product_id}