"""Solutions for the exercises."""
import csv
import itertools
import sqlite3
from collections.abc import Iterable, Iterator
from pathlib import Path

from pipeline import Rejected


def write_rejected(path: str, rejected: Iterable[Rejected]) -> None:
    """Exercise 1: keep the bad rows where a person can fix them."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["line", "reason"])
        writer.writerows((item.line, item.reason) for item in rejected)


def in_batches[T](items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Exercise 2: load a huge file without holding it in memory."""
    iterator = iter(items)
    while batch := list(itertools.islice(iterator, size)):
        yield batch


def new_files(conn: sqlite3.Connection, folder: Path) -> list[Path]:
    """Exercise 3: files that were not processed yet, oldest name first."""
    conn.execute("CREATE TABLE IF NOT EXISTS processed_files (name TEXT PRIMARY KEY)")
    done = {name for (name,) in conn.execute("SELECT name FROM processed_files")}
    return [path for path in sorted(folder.glob("*.csv")) if path.name not in done]
