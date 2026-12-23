from data import QUERIES
from db import VECTORS, connect, keyword_search, semantic_search

with connect() as conn:
    for i in (0, 5):
        print("Hỏi:", QUERIES[i])
        print("  Từ khóa:")
        for _, score, content in keyword_search(conn, QUERIES[i]):
            print(f"    {score:.3f}  {content}")
        print("  Vector:")
        for _, distance, content in semantic_search(conn, VECTORS["queries"][i]):
            print(f"    {distance:.3f}  {content}")
