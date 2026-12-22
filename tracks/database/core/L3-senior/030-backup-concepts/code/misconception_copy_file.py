"""Copying only the main file of a live WAL database misses committed rows."""
import os
import shutil
import sqlite3
import tempfile

from shop_db import create, summary

with tempfile.TemporaryDirectory() as folder:
    path, live = create(folder)
    live.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    with live:
        live.execute("INSERT INTO orders (total) VALUES (999)")
    print("live :", summary(live))
    print("files:", sorted(os.listdir(folder)))

    copy_path = os.path.join(folder, "copy.db")
    shutil.copyfile(path, copy_path)
    copy = sqlite3.connect(copy_path)
    print("copy :", summary(copy), copy.execute("PRAGMA integrity_check").fetchone()[0])
    copy.close()
    live.close()
