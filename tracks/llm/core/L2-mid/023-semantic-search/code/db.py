"""Connection, table and the two searches. The server comes from the PG* environment variables."""
import json
from pathlib import Path

import psycopg

from data import DOCS

VECTORS = json.loads(Path(__file__).with_name("vectors.json").read_text(encoding="utf-8"))


def literal(vector):
    return "[" + ",".join(map(str, vector)) + "]"


def connect():
    """A connection holding a temporary `docs` table with every document."""
    conn = psycopg.connect(autocommit=True)
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    conn.execute("""
        CREATE TEMP TABLE docs (
            id INTEGER PRIMARY KEY,
            topic TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding VECTOR(384) NOT NULL
        )
    """)
    for i, ((topic, content), vector) in enumerate(zip(DOCS, VECTORS["docs"], strict=True)):
        conn.execute("INSERT INTO docs VALUES (%s, %s, %s, %s)", (i, topic, content, literal(vector)))
    return conn


def semantic_search(conn, vector, limit=3):
    """(id, distance, content), nearest first."""
    return conn.execute(
        """
        SELECT id, embedding <=> %(q)s::vector AS distance, content
        FROM docs
        ORDER BY embedding <=> %(q)s::vector
        LIMIT %(limit)s
        """,
        {"q": literal(vector), "limit": limit},
    ).fetchall()


def keyword_search(conn, text, limit=3):
    """(id, score, content): documents sharing at least one word with the text."""
    return conn.execute(
        """
        SELECT id, ts_rank(to_tsvector('simple', content), query) AS score, content
        FROM docs,
             (SELECT replace(plainto_tsquery('simple', %(text)s)::text, '&', '|')::tsquery AS query) AS words
        WHERE to_tsvector('simple', content) @@ query
        ORDER BY score DESC, id
        LIMIT %(limit)s
        """,
        {"text": text, "limit": limit},
    ).fetchall()
