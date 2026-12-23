from db import VECTORS, connect, literal


def plan(conn, order_by):
    """The plan's node lines, without the long vector constants."""
    rows = conn.execute(
        f"EXPLAIN (COSTS OFF) SELECT content FROM docs ORDER BY {order_by} LIMIT 3",
        {"q": literal(VECTORS["queries"][0])},
    ).fetchall()
    return [line for (line,) in rows if "Order By:" not in line and "Sort Key:" not in line]


with connect() as conn:
    conn.execute("CREATE INDEX docs_embedding ON docs USING hnsw (embedding vector_cosine_ops)")
    conn.execute("SET enable_seqscan = off")  # 20 rows: otherwise reading them all is cheaper
    for label, order_by in [
        ("<=> (cosine, đúng với index)", "embedding <=> %(q)s::vector"),
        ("<-> (L2, khác với index)", "embedding <-> %(q)s::vector"),
        ("1 - (<=>) DESC", "1 - (embedding <=> %(q)s::vector) DESC"),
    ]:
        print(label)
        for line in plan(conn, order_by):
            print("   ", line)
