from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import schema
from deps import get_db

router = APIRouter(prefix="/books", tags=["Books"])


@router.post("/", response_model=schema.BookOut)
async def create_book(book: schema.BookCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_book(db=db, book=book)


@router.get("/", response_model=list[schema.BookOut])
async def get_books(db: AsyncSession = Depends(get_db)):
    return await crud.get_books(db=db)


@router.get("/{book_id}", response_model=schema.BookOut)
async def get_book(book_id: int, db: AsyncSession = Depends(get_db)):
    db_book = await crud.get_book(db=db, book_id=book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book topilmadi")
    return db_book


@router.put("/{book_id}", response_model=schema.BookOut)
async def update_book(book_id: int, book: schema.BookUpdate, db: AsyncSession = Depends(get_db)):
    db_book = await crud.update_book(db=db, book_id=book_id, book=book)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book topilmadi")
    return db_book


@router.delete("/{book_id}")
async def delete_book(book_id: int, db: AsyncSession = Depends(get_db)):
    is_deleted = await crud.delete_book(db=db, book_id=book_id)
    if not is_deleted:
        raise HTTPException(status_code=404, detail="Book topilmadi")
    return {"message": "Book o'chirildi"}
