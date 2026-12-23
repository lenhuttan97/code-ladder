"""Ask your own documents. Needs a PostgreSQL server (PG* variables), sentence-transformers
and ANTHROPIC_API_KEY (paid). Usage: python ask.py <folder of .md files> "<question>"
"""
import sys

import anthropic
import psycopg

from app import Assistant
from chunks import load_chunks
from embedders import E5Embedder
from store import Store


def ask_folder(folder, question, conn, embedder, client, table="chunks"):
    store = Store(conn, table)
    store.sync(load_chunks(folder), embedder)
    return Assistant(store, embedder, client).ask(question)


if __name__ == "__main__":
    folder, question = sys.argv[1:]
    with psycopg.connect(autocommit=True) as conn:
        text, sources = ask_folder(folder, question, conn, E5Embedder(), anthropic.Anthropic())
    print(text)
    for source in sources:
        print(" -", source)
