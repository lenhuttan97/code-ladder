import os

from alembic import context
from sqlalchemy import create_engine

from models import Base

url = os.environ.get("DATABASE_URL", "sqlite:///shop.db")

with create_engine(url).connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()
