from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/news/id/')
async def get_news_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_news_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/news/')
async def get_news(db: Session = Depends(get_db)):
    try:
        return await service.get_news(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/news/id/')
async def put_news_id(raw_data: schemas.PutNewsId, db: Session = Depends(get_db)):
    try:
        return await service.put_news_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/news/id/')
async def delete_news_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_news_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/get/news')
async def get_get_news(db: Session = Depends(get_db)):
    try:
        return await service.get_get_news(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/news_data')
async def get_news_data(db: Session = Depends(get_db)):
    try:
        return await service.get_news_data(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/new')
async def get_new(db: Session = Depends(get_db)):
    try:
        return await service.get_new(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/news/')
async def post_news(raw_data: schemas.PostNews, db: Session = Depends(get_db)):
    try:
        return await service.post_news(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

