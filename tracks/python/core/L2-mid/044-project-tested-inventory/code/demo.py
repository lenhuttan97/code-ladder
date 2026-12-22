import logging
import sqlite3
import sys
from contextlib import closing

from inventory import Inventory, InventoryError

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)

with closing(sqlite3.connect(":memory:")) as conn:
    inventory = Inventory(conn)
    inventory.add_product("TEA", "Trà", low_mark=5)
    inventory.receive("TEA", 10)
    inventory.ship("TEA", 6)
    for action in (lambda: inventory.ship("TEA", 9), lambda: inventory.receive("CAKE", 1)):
        try:
            action()
        except InventoryError as error:
            print(f"{type(error).__name__}: {error}")
    print("sắp hết:", [product.name for product in inventory.low_stock()])
    print("lịch sử:", inventory.history("TEA"))
