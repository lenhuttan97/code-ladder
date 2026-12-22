from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from models import Author, Base, Book

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    lan = Author(name="Lan", books=[Book(title="Học SQL", price=90), Book(title="Học Git", price=60)])
    session.add_all([lan, Author(name="Minh", books=[Book(title="Học Python", price=120)])])
    print("id before commit:", lan.id)
    session.commit()
    print("id after commit:", lan.id)

with Session(engine) as session:
    cheap = select(Book).where(Book.price < 100).order_by(Book.price)
    print("cheap:", [book.title for book in session.scalars(cheap)])

    book = session.get(Book, 1)
    print("author:", book.author.name, "| missing:", session.get(Book, 99))

    totals = select(Author.name, func.count(Book.id), func.sum(Book.price)).join(Author.books).group_by(Author.id)
    print("totals:", [tuple(row) for row in session.execute(totals)])

    book.price = 95
    print("changed:", book in session.dirty)
    session.commit()

with Session(engine) as session:
    print("saved:", session.scalar(select(Book.price).where(Book.id == 1)))
    session.delete(session.get(Author, 1))
    session.commit()
    print("books left:", session.scalars(select(Book.title)).all())
