"""Lost update: two buyers read 10, then both write their own result."""
import tempfile

from shop_db import connect, create, stock

with tempfile.TemporaryDirectory() as folder:
    path = create(folder)
    a, b = connect(path), connect(path)
    seen_by_a = stock(a, 1)
    seen_by_b = stock(b, 1)
    a.execute("UPDATE products SET stock = ? WHERE id = 1", (seen_by_a - 3,))
    b.execute("UPDATE products SET stock = ? WHERE id = 1", (seen_by_b - 4,))
    print("sold 3 + 4, stock left:", stock(a, 1))
    a.close()
    b.close()
