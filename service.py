from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_news_id(db: Session, id: int):

    query = db.query(models.News)
    query = query.filter(and_(models.News.id == id))

    news_one = query.first()

    news_one = (
        (news_one.to_dict() if hasattr(news_one, "to_dict") else vars(news_one))
        if news_one
        else news_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"news_one": news_one},
    }
    return res


async def get_news(db: Session):

    query = db.query(models.News)

    news_all = query.all()
    news_all = [new_data.to_dict() for new_data in news_all] if news_all else news_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"news_all": news_all},
    }
    return res


async def put_news_id(db: Session, raw_data: schemas.PutNewsId):
    id: int = raw_data.id
    title: str = raw_data.title
    content: str = raw_data.content
    author: str = raw_data.author
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.News)
    query = query.filter(and_(models.News.id == id))
    news_edited_record = query.first()

    if news_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "author": author,
            "content": content,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(news_edited_record, key, value)

        db.commit()
        db.refresh(news_edited_record)

        news_edited_record = (
            news_edited_record.to_dict()
            if hasattr(news_edited_record, "to_dict")
            else vars(news_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"news_edited_record": news_edited_record},
    }
    return res


async def delete_news_id(db: Session, id: int):

    query = db.query(models.News)
    query = query.filter(and_(models.News.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        news_deleted = record_to_delete.to_dict()
    else:
        news_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"news_deleted": news_deleted},
    }
    return res


async def get_get_news(db: Session):

    import requests

    headers = {"Content-Type": "application/json"}
    params = None
    json_data = None
    apiResponse = requests.get(
        "https://worldnewsapi.com/", headers=headers, params=params, json=json_data
    )
    get_records = apiResponse.text

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"get_records": get_records},
    }
    return res


async def get_news_data(db: Session):

    import requests

    headers = {"Content-Type": "application/json"}
    params = None
    json_data = None
    apiResponse = requests.get(
        "https://www.newsdatahub.com/", headers=headers, params=params, json=json_data
    )
    news_data = apiResponse.text

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"news_data": news_data},
    }
    return res


async def get_new(db: Session):

    import requests

    headers = {"Content-Type": "application/json"}
    params = None
    json_data = None
    apiResponse = requests.get(
        "https://worldnewsapi.com/", headers=headers, params=params, json=json_data
    )
    news = apiResponse.text

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"news": news},
    }
    return res


async def post_news(db: Session, raw_data: schemas.PostNews):
    title: str = raw_data.title
    content: str = raw_data.content
    author: str = raw_data.author
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "title": title,
        "author": author,
        "content": content,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_news = models.News(**record_to_be_added)
    db.add(new_news)
    db.commit()
    db.refresh(new_news)
    news_inserted_record = new_news.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"news_inserted_record": news_inserted_record},
    }
    return res
