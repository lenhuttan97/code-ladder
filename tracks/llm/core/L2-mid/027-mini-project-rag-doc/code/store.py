"""Chunks and vectors in PostgreSQL with pgvector."""
import hashlib


def literal(vector):
    return "[" + ",".join(map(str, vector)) + "]"


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


class Store:
    def __init__(self, conn, table="chunks"):
        self.conn, self.table = conn, table
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conn.execute(f"""
            CREATE TABLE IF NOT EXISTS {table} (
                source TEXT PRIMARY KEY,
                content TEXT NOT NULL,
                digest TEXT NOT NULL,
                embedding VECTOR(384) NOT NULL
            )
        """)

    def sync(self, chunks, embedder):
        """Make the table match `chunks`, embedding only new or changed ones. Returns (embedded, removed)."""
        known = dict(self.conn.execute(f"SELECT source, digest FROM {self.table}").fetchall())
        changed = [c for c in chunks if known.get(c.source) != digest(c.text)]
        removed = sorted(set(known) - {c.source for c in chunks})
        vectors = embedder.passages([c.text for c in changed]) if changed else []
        with self.conn.transaction():
            for chunk, vector in zip(changed, vectors, strict=True):
                self.conn.execute(
                    f"""INSERT INTO {self.table} VALUES (%s, %s, %s, %s)
                        ON CONFLICT (source) DO UPDATE
                        SET content = EXCLUDED.content, digest = EXCLUDED.digest, embedding = EXCLUDED.embedding""",
                    (chunk.source, chunk.text, digest(chunk.text), literal(vector)),
                )
            for source in removed:
                self.conn.execute(f"DELETE FROM {self.table} WHERE source = %s", (source,))
        return len(changed), len(removed)

    def search(self, vector, k=3):
        """[(source, content)], nearest first."""
        return self.conn.execute(
            f"SELECT source, content FROM {self.table} ORDER BY embedding <=> %s::vector LIMIT %s",
            (literal(vector), k),
        ).fetchall()
