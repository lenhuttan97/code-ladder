# module: the library
"""Stock keeping: every change is one transaction and leaves a movement record."""
import logging
import sqlite3
from dataclasses import dataclass

logger = logging.getLogger(__name__)

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 0 CHECK (quantity >= 0),
    low_mark INTEGER NOT NULL DEFAULT 0 CHECK (low_mark >= 0)
);
CREATE TABLE IF NOT EXISTS movements (
    id INTEGER PRIMARY KEY,
    sku TEXT NOT NULL REFERENCES products (sku),
    change INTEGER NOT NULL CHECK (change <> 0),
    reason TEXT NOT NULL
);
"""


class InventoryError(Exception):
    """Base class, so callers can catch every expected failure at once."""


class UnknownProduct(InventoryError):
    pass


class DuplicateProduct(InventoryError):
    pass


class NotEnoughStock(InventoryError):
    def __init__(self, sku: str, wanted: int, available: int) -> None:
        super().__init__(f"{sku}: cần {wanted}, còn {available}")
        self.available = available


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    quantity: int = 0
    low_mark: int = 0

    @property
    def is_low(self) -> bool:
        return self.quantity <= self.low_mark


class Inventory:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(SCHEMA)

    def add_product(self, sku: str, name: str, low_mark: int = 0) -> Product:
        try:
            with self._conn:
                self._conn.execute("INSERT INTO products (sku, name, low_mark) VALUES (?, ?, ?)", (sku, name, low_mark))
        except sqlite3.IntegrityError as error:
            if error.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_PRIMARYKEY:
                raise DuplicateProduct(sku) from error
            raise
        return Product(sku, name, low_mark=low_mark)

    def get(self, sku: str) -> Product:
        row = self._conn.execute(
            "SELECT sku, name, quantity, low_mark FROM products WHERE sku = ?", (sku,)
        ).fetchone()
        if row is None:
            raise UnknownProduct(sku)
        return Product(*row)

    def receive(self, sku: str, amount: int) -> Product:
        return self._move(sku, self._positive(amount), "receive")

    def ship(self, sku: str, amount: int) -> Product:
        return self._move(sku, -self._positive(amount), "ship")

    def low_stock(self) -> list[Product]:
        rows = self._conn.execute(
            "SELECT sku, name, quantity, low_mark FROM products WHERE quantity <= low_mark ORDER BY sku"
        )
        return [Product(*row) for row in rows]

    def history(self, sku: str) -> list[tuple[int, str]]:
        return self._conn.execute(
            "SELECT change, reason FROM movements WHERE sku = ? ORDER BY id", (sku,)
        ).fetchall()

    def _move(self, sku: str, change: int, reason: str) -> Product:
        with self._conn:
            updated = self._conn.execute(
                "UPDATE products SET quantity = quantity + ? WHERE sku = ? AND quantity + ? >= 0", (change, sku, change)
            )
            if updated.rowcount == 0:
                raise NotEnoughStock(sku, -change, self.get(sku).quantity)
            self._conn.execute("INSERT INTO movements (sku, change, reason) VALUES (?, ?, ?)", (sku, change, reason))
        product = self.get(sku)
        logger.info("%s sku=%s change=%+d quantity=%d", reason, sku, change, product.quantity)
        if product.is_low:
            logger.warning("low stock sku=%s quantity=%d", sku, product.quantity)
        return product

    @staticmethod
    def _positive(amount: int) -> int:
        if amount <= 0:
            raise ValueError(f"amount must be positive, got {amount}")
        return amount
