from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BookCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    author: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)
    publisher: str = Field(min_length=1, max_length=255)


class BookUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    author: str | None = Field(default=None, min_length=1, max_length=100)
    price: float | None = Field(default=None, gt=0)
    publisher: str | None = Field(default=None, min_length=1, max_length=255)


class BookOut(BookCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class BookList(BaseModel):
    total: int
    page: int
    size: int
    items: list[BookOut]

