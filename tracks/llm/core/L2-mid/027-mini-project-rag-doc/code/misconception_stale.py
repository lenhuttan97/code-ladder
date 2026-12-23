import shutil
import tempfile
from pathlib import Path

import psycopg

from chunks import load_chunks
from embedders import RecordedEmbedder
from store import Store

folder = Path(tempfile.mkdtemp())
shutil.copytree("docs", folder, dirs_exist_ok=True)

with psycopg.connect(autocommit=True) as conn:
    store = Store(conn, "stale")
    store.sync(load_chunks(folder), RecordedEmbedder())

    path = folder / "borrowing.md"
    path.write_text(path.read_text(encoding="utf-8").replace("gia hạn một lần", "gia hạn hai lần"), encoding="utf-8")

    on_disk = next(c.text for c in load_chunks(folder) if c.source == "borrowing.md#Gia hạn")
    stored = conn.execute("SELECT content FROM stale WHERE source = %s", ("borrowing.md#Gia hạn",)).fetchone()[0]
    print("trong file:", on_disk.split("\n")[1][:30])
    print("trong bảng:", stored.split("\n")[1][:30])
