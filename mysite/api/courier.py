from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Courier
from mysite.database.schema import CourierInputSchema, CourierOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


courier_router = APIRouter(prefix='/courier', tags=['Courier CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@courier_router.post('/', response_model= CourierOutSchema)
async def create_review(review:CourierInputSchema, db:Session = Depends(get_db)):
     review_db =  Courier(**review.dict())
     db.add(review_db)
     db.commit()
     db.refresh(review_db)
     return review_db

@courier_router.get('/', response_model=List[CourierOutSchema])
async def list_review(db:Session = Depends(get_db)):
     return db.query(Courier).all()

@courier_router.get('/{courier/}', response_model=CourierOutSchema)
async def detail_review(review_id: int, db:Session = Depends(get_db)):
    review_db = db.query(Courier).filter(Courier.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='error!', status_code=400)
    return review_db

@courier_router.put('/{courier}/', response_model=dict)
async def update_review(review_id: int, review: CourierInputSchema, db: Session = Depends(get_db)):
    review_db = db.query(Courier).filter(Courier.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    for review_key, review_value in review.dict().items():
        setattr(review_db, review_key, review_value)

    db.commit()
    db.refresh(review_db)
    return {'message': 'Категори озгорулду'}


@courier_router.delete('/{courier}/', response_model=dict)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Courier).filter(Courier.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='мындай категору жок', status_code=400)

    db.commit()
    db.delete(review_db)
    return {'message': 'Категори удалит этилди'}

