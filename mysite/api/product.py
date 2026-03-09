from itertools import product

from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Product
from mysite.database.schema import ProductOutSchema, ProductInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


product_router = APIRouter(prefix='/product', tags=['Product CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_router.post('/', response_model= ProductOutSchema)
async def create_review(review:ProductInputSchema, db:Session = Depends(get_db)):
     review_db =  Product(**review.dict())
     db.add(review_db)
     db.commit()
     db.refresh(review_db)
     return review_db

@product_router.get('/', response_model=List[ProductOutSchema])
async def list_review(db:Session = Depends(get_db)):
     return db.query(Product).all()

@product_router.get('/{product/}', response_model=ProductOutSchema)
async def detail_review(review_id: int, db:Session = Depends(get_db)):
    review_db = db.query(Product).filter(Product.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='error!', status_code=400)
    return review_db

@product_router.put('/{product}/', response_model=dict)
async def update_review(review_id: int, review: ProductInputSchema, db: Session = Depends(get_db)):
    review_db = db.query(Product).filter(Product.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    for review_key, review_value in review.dict().items():
        setattr(review_db, review_key, review_value)

    db.commit()
    db.refresh(review_db)
    return {'message': 'Категори озгорулду'}


@product_router.delete('/{product}/', response_model=dict)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Product).filter(Product.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    db.commit()
    db.delete(review_db)
    return {'message': 'Категори удалит этилди'}

