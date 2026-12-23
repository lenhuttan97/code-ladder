import psycopg

from chunks import Chunk, load_chunks
from embedders import RecordedEmbedder
from store import Store

embedder = RecordedEmbedder()
chunks = load_chunks("docs")
new_rule = "Thư viện lớp học > Gia hạn\nBạn được gia hạn hai lần, mỗi lần thêm 7 ngày."
edited = [Chunk(c.source, new_rule) if c.source == "borrowing.md#Gia hạn" else c for c in chunks]

with psycopg.connect(autocommit=True) as conn:
    store = Store(conn, "reindex")
    print("lần đầu (nạp, xóa):", store.sync(chunks, embedder))
    print("chạy lại:", store.sync(chunks, embedder))
    print("sửa một mục:", store.sync(edited, embedder))
    print("xóa mục cuối:", store.sync(edited[:-1], embedder))
