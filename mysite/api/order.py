from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Order
from mysite.database.schema import OrderOutSchema, OrderInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


order_router = APIRouter(prefix='/order', tags=['Order CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@order_router.post('/', response_model= OrderOutSchema)
async def create_review(review:OrderInputSchema, db:Session = Depends(get_db)):
     review_db =  Order(**review.dict())
     db.add(review_db)
     db.commit()
     db.refresh(review_db)
     return review_db

@order_router.get('/', response_model=List[OrderOutSchema])
async def list_review(db:Session = Depends(get_db)):
     return db.query(Order).all()

@order_router.get('/{order/}', response_model=OrderOutSchema)
async def detail_review(review_id: int, db:Session = Depends(get_db)):
    review_db = db.query(Order).filter(Order.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='error!', status_code=400)
    return review_db

@order_router.put('/{order}/', response_model=dict)
async def update_review(review_id: int, review: OrderInputSchema, db: Session = Depends(get_db)):
    review_db = db.query(Order).filter(Order.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    for review_key, review_value in review.dict().items():
        setattr(review_db, review_key, review_value)

    db.commit()
    db.refresh(review_db)
    return {'message': 'Категори озгорулду'}


@order_router.delete('/{order}/', response_model=dict)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Order).filter(Order.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    db.commit()
    db.delete(review_db)
    return {'message': 'Категори удалит этилди'}

