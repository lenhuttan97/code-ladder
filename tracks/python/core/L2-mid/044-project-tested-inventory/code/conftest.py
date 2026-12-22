import sqlite3
from contextlib import closing

import pytest

from inventory import Inventory


@pytest.fixture
def inventory():
    with closing(sqlite3.connect(":memory:")) as conn:
        yield Inventory(conn)


@pytest.fixture
def tea(inventory):
    inventory.add_product("TEA", "Trà", low_mark=5)
    return inventory.receive("TEA", 10)
