from fastapi import APIRouter, HTTPException, Depends
from unicodedata import category

from mysite.database.models import Category
from mysite.database.schema import CategoryOutSchema, CategoryInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


category_router = APIRouter(prefix='/category', tags=['Category CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@category_router.post('/', response_model= CategoryOutSchema)
async def create_review(review:CategoryInputSchema, db:Session = Depends(get_db)):
     review_db =  Category(**review.dict())
     db.add(review_db)
     db.commit()
     db.refresh(review_db)
     return review_db

@category_router.get('/', response_model=List[CategoryOutSchema])
async def list_review(db:Session = Depends(get_db)):
     return db.query(Category).all()

@category_router.get('/{category/}', response_model=CategoryOutSchema)
async def detail_review(review_id: int, db:Session = Depends(get_db)):
    review_db = db.query(Category).filter(Category.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='error!', status_code=400)
    return review_db

@category_router.put('/{category}/', response_model=dict)
async def update_review(review_id: int, review: CategoryInputSchema, db: Session = Depends(get_db)):
    review_db = db.query(Category).filter(Category.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    for review_key, review_value in review.dict().items():
        setattr(review_db, review_key, review_value)

    db.commit()
    db.refresh(review_db)
    return {'message': 'Категори озгорулду'}


@category_router.delete('/{category}/', response_model=dict)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Category).filter(Category.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    db.commit()
    db.delete(review_db)
    return {'message': 'Категори удалит этилди'}

