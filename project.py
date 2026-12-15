from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session
from pydantic import BaseModel

try:
    from .database import get_db
    from . import model
except ImportError:
    from database import get_db
    import model


app = FastAPI()


class BookStore(BaseModel):
    id: int
    title: str
    author: str
    published_year: int


@app.post("/books")
def create_book(book: BookStore, db: Session = Depends(get_db)):
    new_books = model.Book(
        id=book.id, title=book.title, author=book.author, published_year=book.published_year)
    db.add(new_books)
    db.commit()
    db.refresh(new_books)
    return new_books


@app.get("/books")
def get_book(db: Session = Depends(get_db)):
    books = db.query(model.Book).all()
    return books
