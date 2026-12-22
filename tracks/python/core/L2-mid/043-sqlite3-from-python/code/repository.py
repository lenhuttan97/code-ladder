# module used by the tests
import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    title: str
    price: int
    id: int | None = None


class DuplicateTitle(Exception):
    pass


class BookRepository:
    """The only place that knows SQL; callers see Book objects."""

    def __init__(self, conn):
        self._conn = conn

    def create_schema(self):
        with self._conn:
            self._conn.execute(
                "CREATE TABLE IF NOT EXISTS books ("
                " id INTEGER PRIMARY KEY, title TEXT NOT NULL UNIQUE, price INTEGER NOT NULL CHECK (price > 0))"
            )

    def add(self, book):
        try:
            with self._conn:
                cursor = self._conn.execute("INSERT INTO books (title, price) VALUES (?, ?)", (book.title, book.price))
        except sqlite3.IntegrityError as error:
            if error.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_UNIQUE:
                raise DuplicateTitle(book.title) from error
            raise
        return Book(book.title, book.price, cursor.lastrowid)

    def find(self, book_id):
        row = self._conn.execute("SELECT title, price, id FROM books WHERE id = ?", (book_id,)).fetchone()
        return Book(*row) if row else None

    def cheaper_than(self, price):
        rows = self._conn.execute("SELECT title, price, id FROM books WHERE price < ? ORDER BY price, id", (price,))
        return [Book(*row) for row in rows]

    def change_price(self, book_id, price):
        """Return False when the book does not exist."""
        with self._conn:
            cursor = self._conn.execute("UPDATE books SET price = ? WHERE id = ?", (price, book_id))
        return cursor.rowcount == 1

    def import_all(self, books):
        """Add every book, or none of them."""
        with self._conn:
            self._conn.executemany("INSERT INTO books (title, price) VALUES (?, ?)", [(b.title, b.price) for b in books])
