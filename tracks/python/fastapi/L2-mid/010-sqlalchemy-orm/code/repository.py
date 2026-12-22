# module: solutions for the exercises
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from models import Author, Book


def search_books(session: Session, text: str, limit: int = 10) -> list[Book]:
    statement = select(Book).where(Book.title.contains(text, autoescape=True)).order_by(Book.title).limit(limit)
    return list(session.scalars(statement))


def authors_without_books(session: Session) -> list[str]:
    return list(session.scalars(select(Author.name).where(~Author.books.any()).order_by(Author.name)))


def most_expensive_by_author(session: Session) -> dict[str, int]:
    statement = select(Author.name, func.max(Book.price)).join(Author.books).group_by(Author.id)
    return dict(session.execute(statement).tuples().all())
