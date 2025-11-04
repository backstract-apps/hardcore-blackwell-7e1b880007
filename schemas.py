from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class News(BaseModel):
    title: str
    content: str
    author: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadNews(BaseModel):
    title: str
    content: str
    author: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PutNewsId(BaseModel):
    id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    author: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostNews(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    author: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

