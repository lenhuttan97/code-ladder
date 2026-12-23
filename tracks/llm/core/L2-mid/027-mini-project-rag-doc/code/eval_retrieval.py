import psycopg

from chunks import load_chunks
from embedders import RecordedEmbedder
from eval_set import EVAL_SET
from store import Store

embedder = RecordedEmbedder()
with psycopg.connect(autocommit=True) as conn:
    store = Store(conn, "eval_retrieval")
    store.sync(load_chunks("docs"), embedder)
    cases = [(q, source) for q, source, _ in EVAL_SET if source]
    for k in [1, 3, 5]:
        missed = [q for q, source in cases if source not in [s for s, _ in store.search(embedder.query(q), k)]]
        print(f"k={k}: tìm đúng nguồn {len(cases) - len(missed)}/{len(cases)}")
        if k == 3:
            for question in missed:
                print("   trượt:", question)
