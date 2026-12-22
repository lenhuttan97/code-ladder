import random
import sqlite3

from btree import BTree

increasing = list(range(20_000))
shuffled = random.Random(1).sample(increasing, len(increasing))


def fill_small_tree(keys):
    tree = BTree(capacity=100)
    for key in keys:
        tree.insert(key)
    return len(list(tree.levels())[-1])


def fill_sqlite(keys):
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, note TEXT)")
    conn.executemany("INSERT INTO items VALUES (?, ?)", ((key, "x" * 80) for key in keys))
    return conn.execute("PRAGMA page_count").fetchone()[0]


for name, keys in [("increasing", increasing), ("random", shuffled)]:
    print(f"{name}: small tree {fill_small_tree(keys)} leaves, SQLite {fill_sqlite(keys)} pages")
