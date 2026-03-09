from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Store
from mysite.database.schema import StoreOutSchema, StoreInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


store_router = APIRouter(prefix='/store', tags=['Store CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@store_router.post('/', response_model= StoreOutSchema)
async def create_review(review:StoreInputSchema, db:Session = Depends(get_db)):
     review_db =  Store(**review.dict())
     db.add(review_db)
     db.commit()
     db.refresh(review_db)
     return review_db

@store_router.get('/', response_model=List[StoreOutSchema])
async def list_review(db:Session = Depends(get_db)):
     return db.query(Store).all()

@store_router.get('/{store/}', response_model=StoreOutSchema)
async def detail_review(review_id: int, db:Session = Depends(get_db)):
    review_db = db.query(Store).filter(Store.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='error!', status_code=400)
    return review_db

@store_router.put('/{store}/', response_model=dict)
async def update_review(review_id: int, review: StoreInputSchema, db: Session = Depends(get_db)):
    review_db = db.query(Store).filter(Store.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    for review_key, review_value in review.dict().items():
        setattr(review_db, review_key, review_value)

    db.commit()
    db.refresh(review_db)
    return {'message': 'Категори озгорулду'}


@store_router.delete('/{store}/', response_model=dict)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Store).filter(Store.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    db.commit()
    db.delete(review_db)
    return {'message': 'Категори удалит этилди'}

