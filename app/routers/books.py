from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_database
from app.models import Book
from app.schemas import BookCreate, BookList, BookOut, BookUpdate


router = APIRouter(prefix="/books", tags=["books"])
Database = Annotated[AsyncSession, Depends(get_database)]


@router.get("", response_model=BookList)
async def list_books(
    db: Database,
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    name: str | None = Query(default=None, min_length=1),
) -> BookList:
    filters = [Book.name.contains(name)] if name else []
    total = await db.scalar(select(func.count(Book.id)).where(*filters))
    result = await db.execute(
        select(Book)
        .where(*filters)
        .order_by(Book.id.desc())
        .offset((page - 1) * size)
        .limit(size)
    )
    books = list(result.scalars().all())
    return BookList(total=total or 0, page=page, size=size, items=books)


@router.get("/{book_id}", response_model=BookOut)
async def get_book(book_id: int, db: Database) -> Book:
    book = await db.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("", response_model=BookOut, status_code=status.HTTP_201_CREATED)
async def create_book(payload: BookCreate, db: Database) -> Book:
    book = Book(**payload.model_dump())
    db.add(book)
    await db.commit()
    await db.refresh(book)
    return book


@router.patch("/{book_id}", response_model=BookOut)
async def update_book(book_id: int, payload: BookUpdate, db: Database) -> Book:
    book = await db.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(book, field, value)
    await db.commit()
    await db.refresh(book)
    return book


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int, db: Database) -> Response:
    book = await db.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    await db.delete(book)
    await db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

