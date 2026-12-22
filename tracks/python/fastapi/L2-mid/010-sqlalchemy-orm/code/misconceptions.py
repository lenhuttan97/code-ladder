from sqlalchemy import create_engine, select
from sqlalchemy.exc import IntegrityError, PendingRollbackError
from sqlalchemy.orm import Session
from sqlalchemy.orm.exc import DetachedInstanceError

from models import Author, Base

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add(Author(name="Lan"))
with Session(engine) as session:
    print("no commit:", session.scalars(select(Author.name)).all())

with Session(engine) as session:
    author = Author(name="Lan")
    session.add(author)
    session.commit()
try:
    print(author.name)
except DetachedInstanceError as error:
    print("outside the session:", type(error).__name__)

with Session(engine) as session:
    session.add(Author(name="Lan"))
    try:
        session.flush()
    except IntegrityError as error:
        print("IntegrityError:", error.orig)
    try:
        session.scalars(select(Author)).all()
    except PendingRollbackError as error:
        print("still broken:", type(error).__name__)
    session.rollback()
    print("after rollback:", len(session.scalars(select(Author)).all()))
