"""Extract sales from CSV, validate and clean them, then load them into SQLite."""
import csv
import logging
import sqlite3
from collections.abc import Iterable, Iterator
from dataclasses import astuple, dataclass
from datetime import date

log = logging.getLogger("pipeline")


@dataclass(frozen=True)
class Sale:
    order_id: int
    sold_on: str
    product: str
    quantity: int
    price: int


@dataclass(frozen=True)
class Rejected:
    line: int
    reason: str


def extract(path: str) -> Iterator[tuple[int, dict[str, str]]]:
    """Yield (line number, raw row), one row at a time."""
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield reader.line_num, row


def parse(row: dict[str, str]) -> Sale:
    """Turn text into typed values. Raise ValueError when the row cannot be trusted."""
    sale = Sale(
        order_id=int(row["order_id"]),
        sold_on=date.fromisoformat(row["sold_on"]).isoformat(),
        product=row["product"].strip().lower(),
        quantity=int(row["quantity"]),
        price=int(row["price"]),
    )
    if not sale.product:
        raise ValueError("product is empty")
    if sale.quantity <= 0 or sale.price < 0:
        raise ValueError(f"bad quantity or price: {sale.quantity}, {sale.price}")
    return sale


def transform(rows: Iterable[tuple[int, dict[str, str]]], rejected: list[Rejected]) -> Iterator[Sale]:
    for line, row in rows:
        try:
            yield parse(row)
        except (ValueError, TypeError, AttributeError) as error:
            rejected.append(Rejected(line, str(error)))
            log.warning("line %d rejected: %s", line, error)


def load(conn: sqlite3.Connection, sales: Iterable[Sale]) -> int:
    """Write everything in one transaction. Running it again changes nothing."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            order_id INTEGER PRIMARY KEY,
            sold_on TEXT NOT NULL,
            product TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price INTEGER NOT NULL
        )
    """)
    with conn:
        conn.executemany("""
            INSERT INTO sales VALUES (?, ?, ?, ?, ?)
            ON CONFLICT (order_id) DO UPDATE SET
                sold_on = excluded.sold_on, product = excluded.product,
                quantity = excluded.quantity, price = excluded.price
        """, (astuple(sale) for sale in sales))
    return int(conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0])


def run(path: str, conn: sqlite3.Connection, max_rejected_share: float = 0.5) -> list[Rejected]:
    rejected: list[Rejected] = []
    sales = list(transform(extract(path), rejected))
    read = len(sales) + len(rejected)
    if read and len(rejected) / read > max_rejected_share:
        raise RuntimeError(f"{len(rejected)} of {read} rows rejected, nothing was loaded")
    stored = load(conn, sales)
    log.info("read %d, rejected %d, rows in table %d", read, len(rejected), stored)
    return rejected
