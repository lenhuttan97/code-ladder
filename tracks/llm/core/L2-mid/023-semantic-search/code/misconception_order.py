from db import VECTORS, connect, literal

with connect() as conn:
    rows = conn.execute(
        "SELECT embedding <=> %(q)s::vector AS distance, content FROM docs ORDER BY distance DESC LIMIT 3",
        {"q": literal(VECTORS["queries"][0])},
    ).fetchall()
    for distance, content in rows:
        print(f"{distance:.3f}  {content}")
