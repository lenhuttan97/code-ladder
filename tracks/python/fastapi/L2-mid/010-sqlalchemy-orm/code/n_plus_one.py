from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import Session, selectinload

from models import Author, Base, Book

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    session.add_all(Author(name=f"a{n}", books=[Book(title=f"b{n}", price=1)]) for n in range(20))
    session.commit()

queries = []
event.listen(engine, "before_cursor_execute", lambda *args: queries.append(args[2]))

for label, statement in (("lazy", select(Author)), ("selectinload", select(Author).options(selectinload(Author.books)))):
    queries.clear()
    with Session(engine) as session:
        for author in session.scalars(statement):
            len(author.books)
    print(f"{label}: {len(queries)} queries for 20 authors")
