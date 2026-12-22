"""Apply or revert numbered SQL migrations; the version lives inside the database."""
import sqlite3
import sys
from pathlib import Path

MIGRATIONS = Path(__file__).parent / "migrations"


def current_version(conn):
    return conn.execute("PRAGMA user_version").fetchone()[0]


def find_script(folder, version, direction):
    matches = list(folder.glob(f"{version:03d}_*.{direction}.sql"))
    if len(matches) != 1:
        raise FileNotFoundError(f"need exactly one {direction} script for version {version}")
    return matches[0]


def run_step(conn, script, new_version):
    """Run one script and record the new version in the same transaction."""
    sql = script.read_text(encoding="utf-8")
    try:
        conn.executescript(f"BEGIN;\n{sql}\nPRAGMA user_version = {new_version};\nCOMMIT;")
    except sqlite3.Error:
        if conn.in_transaction:
            conn.execute("ROLLBACK")
        raise
    print(f"{script.name}: now at version {new_version}")


def migrate(conn, target, folder=MIGRATIONS):
    while current_version(conn) < target:
        version = current_version(conn) + 1
        run_step(conn, find_script(folder, version, "up"), version)
    while current_version(conn) > target:
        version = current_version(conn)
        run_step(conn, find_script(folder, version, "down"), version - 1)


if __name__ == "__main__":
    database, target = sys.argv[1], int(sys.argv[2])
    connection = sqlite3.connect(database, isolation_level=None)
    try:
        migrate(connection, target)
    finally:
        connection.close()
