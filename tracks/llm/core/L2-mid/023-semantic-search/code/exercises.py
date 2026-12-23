"""Solutions for the You Do exercises."""
from db import literal


def search_in_topic(conn, vector, topic, limit=3):
    return conn.execute(
        "SELECT id, content FROM docs WHERE topic = %(topic)s ORDER BY embedding <=> %(q)s::vector LIMIT %(limit)s",
        {"topic": topic, "q": literal(vector), "limit": limit},
    ).fetchall()


def similar_documents(conn, doc_id, limit=3):
    """Ids of the documents closest to one document, excluding itself."""
    rows = conn.execute(
        """
        SELECT other.id FROM docs AS this JOIN docs AS other ON other.id <> this.id
        WHERE this.id = %s
        ORDER BY other.embedding <=> this.embedding
        LIMIT %s
        """,
        (doc_id, limit),
    ).fetchall()
    return [row[0] for row in rows]


def within(conn, vector, max_distance):
    """Ids closer than max_distance, nearest first; may be empty."""
    rows = conn.execute(
        """
        SELECT id FROM docs
        WHERE embedding <=> %(q)s::vector < %(max)s
        ORDER BY embedding <=> %(q)s::vector
        """,
        {"q": literal(vector), "max": max_distance},
    ).fetchall()
    return [row[0] for row in rows]


def search_with_similarity(conn, vector, limit=3):
    """(id, similarity) with similarity = 1 - cosine distance, most similar first."""
    return conn.execute(
        """
        SELECT id, 1 - (embedding <=> %(q)s::vector) AS similarity
        FROM docs
        ORDER BY embedding <=> %(q)s::vector
        LIMIT %(limit)s
        """,
        {"q": literal(vector), "limit": limit},
    ).fetchall()
