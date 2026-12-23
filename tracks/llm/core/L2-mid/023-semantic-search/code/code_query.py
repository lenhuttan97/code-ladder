from db import VECTORS, connect, keyword_search, semantic_search

with connect() as conn:
    print("Từ khóa 'E-1042':")
    for _, score, content in keyword_search(conn, "E-1042"):
        print(f"  {score:.3f}  {content}")
    print("Vector 'E-1042':")
    for _, distance, content in semantic_search(conn, VECTORS["code_queries"][1]):
        print(f"  {distance:.3f}  {content}")
