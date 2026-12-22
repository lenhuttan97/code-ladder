"""Run SQL files against one in-memory SQLite database and print every result."""
import sqlite3
import sys


def split_statements(script):
    """Yield one SQL statement at a time, keeping ';' inside strings and triggers."""
    buffer = ""
    for piece in script.rstrip().removesuffix(";").split(";"):
        buffer += piece + ";"
        if sqlite3.complete_statement(buffer):
            yield buffer.strip()
            buffer = ""


def run_files(paths):
    # isolation_level=None: BEGIN and COMMIT come only from the .sql files.
    conn = sqlite3.connect(":memory:", isolation_level=None)
    failed = False
    for path in paths:
        with open(path, encoding="utf-8") as f:
            script = f.read()
        for statement in split_statements(script):
            try:
                cursor = conn.execute(statement)
            except sqlite3.Error as error:
                print("ERROR:", error)
                failed = True
                continue
            if cursor.description is None:
                continue
            print("-- " + " | ".join(column[0] for column in cursor.description))
            for row in cursor:
                print(" | ".join("NULL" if v is None else str(v) for v in row))
    conn.close()
    return failed


if __name__ == "__main__":
    sys.exit(1 if run_files(sys.argv[1:]) else 0)
