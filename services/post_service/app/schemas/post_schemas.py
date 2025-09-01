from typing import Optional
import uuid

from pydantic import BaseModel, ConfigDict
from datetime import datetime


class PostCreate(BaseModel):
    title: str
    content: str


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class PostResponseFull(BaseModel):
    id: uuid.UUID
    title: str
    content: str
    object_key: str
    unique_hash: str
    author_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PostResponseShort(BaseModel):
    id: uuid.UUID
    title: str
    content: str
    author_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PostResponseWithURL(PostResponseShort):
    short_url: str


class PaginatedPostsResponse(BaseModel):
    items: list[PostResponseShort]
    limit: int
    offset: int
    total: int

    model_config = ConfigDict(from_attributes=True)
