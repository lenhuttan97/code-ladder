"""Take a full backup, then prove that it can be restored."""
import os
import shutil
import sqlite3
import tempfile

from shop_db import create, summary


def take_backup(source, target_path):
    """Copy a live database and return the summary the copy must have."""
    target = sqlite3.connect(target_path)
    try:
        source.backup(target)
        return summary(target)
    finally:
        target.close()


def restore_and_check(backup_path, restored_path, expected):
    """Restore into a new file. Raise when the result cannot be trusted."""
    shutil.copyfile(backup_path, restored_path)
    conn = sqlite3.connect(restored_path)
    try:
        health = conn.execute("PRAGMA integrity_check").fetchone()[0]
        if health != "ok":
            raise RuntimeError(f"damaged backup: {health}")
        if summary(conn) != expected:
            raise RuntimeError(f"expected {expected}, restored {summary(conn)}")
    finally:
        conn.close()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        _, live = create(folder)
        backup_path = os.path.join(folder, "backup.db")
        expected = take_backup(live, backup_path)
        print("backup holds:", expected)

        with live:
            live.execute("INSERT INTO orders (total) VALUES (999)")
            live.execute("DELETE FROM orders WHERE id = 1")
        print("live now   :", summary(live))

        restore_and_check(backup_path, os.path.join(folder, "restored.db"), expected)
        print("restore test: ok")
        live.close()
