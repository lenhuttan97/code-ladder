from data import CODE_QUERIES, QUERIES
from db import VECTORS, connect, keyword_search, semantic_search


def hits(rows_per_query, right_ids, k):
    return sum(right in [row[0] for row in rows[:k]] for rows, right in zip(rows_per_query, right_ids))


with connect() as conn:
    groups = [
        ("diễn đạt khác", QUERIES, VECTORS["queries"], range(len(QUERIES))),
        ("mã lỗi", [q for q, _ in CODE_QUERIES], VECTORS["code_queries"], [d for _, d in CODE_QUERIES]),
    ]
    for label, texts, vectors, right_ids in groups:
        by_word = [keyword_search(conn, text) for text in texts]
        by_vector = [semantic_search(conn, vector) for vector in vectors]
        print(f"{label} ({len(texts)} câu)")
        for name, rows in [("từ khóa", by_word), ("vector", by_vector)]:
            print(f"  {name:8} top-1 {hits(rows, right_ids, 1):>2}   top-3 {hits(rows, right_ids, 3):>2}")
