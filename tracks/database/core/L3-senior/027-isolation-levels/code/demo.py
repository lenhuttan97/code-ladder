"""Non-repeatable read and phantom: one snapshot per statement or per transaction."""
import tempfile

from shop_db import connect, count, create, stock


def report(path, one_snapshot):
    """B reads twice; A commits two changes in between."""
    a, b = connect(path), connect(path)
    if one_snapshot:
        b.execute("BEGIN")
    before = (stock(b, 1), count(b))
    a.execute("BEGIN")
    a.execute("UPDATE products SET stock = stock - 3 WHERE id = 1")
    a.execute("INSERT INTO products (name, stock) VALUES ('Ruler', 8)")
    a.execute("COMMIT")
    after = (stock(b, 1), count(b))
    if one_snapshot:
        b.execute("COMMIT")
    a.close()
    b.close()
    return before, after


for one_snapshot in (False, True):
    with tempfile.TemporaryDirectory() as folder:
        before, after = report(create(folder), one_snapshot)
    name = "one snapshot per transaction" if one_snapshot else "one snapshot per statement"
    print(name)
    print("  first read :", before)
    print("  second read:", after)
