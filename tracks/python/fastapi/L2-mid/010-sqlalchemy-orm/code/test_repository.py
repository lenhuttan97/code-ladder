import pytest
from sqlalchemy import create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Author, Base, Book
from repository import authors_without_books, most_expensive_by_author, search_books


@pytest.fixture
def session():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add_all([
            Author(name="Lan", books=[Book(title="Giảm 100%", price=50), Book(title="Giảm 1000 lỗi", price=70)]),
            Author(name="Hoa"),
        ])
        session.commit()
        yield session
    engine.dispose()


def test_search_treats_percent_as_text(session):
    assert [book.title for book in search_books(session, "100%")] == ["Giảm 100%"]
    assert len(search_books(session, "Giảm", limit=1)) == 1


def test_authors_without_books(session):
    assert authors_without_books(session) == ["Hoa"]


def test_most_expensive(session):
    assert most_expensive_by_author(session) == {"Lan": 70}


def test_price_must_be_positive(session):
    session.add(Book(title="x", price=0, author_id=1))
    with pytest.raises(IntegrityError):
        session.flush()
