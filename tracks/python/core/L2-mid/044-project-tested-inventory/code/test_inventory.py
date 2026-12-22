import sqlite3
from contextlib import closing

import pytest

from inventory import DuplicateProduct, Inventory, NotEnoughStock, UnknownProduct


def test_receive_and_ship(inventory, tea):
    assert inventory.ship("TEA", 3).quantity == 7
    assert inventory.get("TEA").quantity == 7
    assert inventory.history("TEA") == [(10, "receive"), (-3, "ship")]


def test_can_ship_everything_but_not_more(inventory, tea):
    assert inventory.ship("TEA", 10).quantity == 0
    with pytest.raises(NotEnoughStock) as caught:
        inventory.ship("TEA", 1)
    assert caught.value.available == 0


def test_refused_shipment_changes_nothing(inventory, tea):
    with pytest.raises(NotEnoughStock, match="TEA: cần 11, còn 10"):
        inventory.ship("TEA", 11)
    assert inventory.get("TEA").quantity == 10
    assert inventory.history("TEA") == [(10, "receive")]


@pytest.mark.parametrize("method", ["receive", "ship"])
@pytest.mark.parametrize("amount", [0, -1])
def test_rejects_bad_amounts(inventory, tea, method, amount):
    with pytest.raises(ValueError):
        getattr(inventory, method)("TEA", amount)


@pytest.mark.parametrize("action", [
    pytest.param(lambda inventory: inventory.get("NOPE"), id="get"),
    pytest.param(lambda inventory: inventory.ship("NOPE", 1), id="ship"),
    pytest.param(lambda inventory: inventory.receive("NOPE", 1), id="receive"),
])
def test_unknown_product(inventory, action):
    with pytest.raises(UnknownProduct):
        action(inventory)


def test_duplicate_product(inventory, tea):
    with pytest.raises(DuplicateProduct):
        inventory.add_product("TEA", "Trà khác")
    with pytest.raises(sqlite3.IntegrityError):
        inventory.add_product("BAD", "Sai", low_mark=-1)


def test_failed_history_write_undoes_the_stock_change(inventory, tea):
    inventory._conn.execute("DROP TABLE movements")
    with pytest.raises(sqlite3.OperationalError):
        inventory.ship("TEA", 1)
    assert inventory.get("TEA").quantity == 10


def test_low_stock_is_logged_at_the_mark(inventory, tea, caplog):
    inventory.ship("TEA", 4)
    assert caplog.records == []
    inventory.ship("TEA", 1)
    assert [record.message for record in caplog.records] == ["low stock sku=TEA quantity=5"]
    assert [product.sku for product in inventory.low_stock()] == ["TEA"]


def test_data_survives_a_restart(tmp_path):
    path = tmp_path / "stock.db"
    for expected in (2, 4):
        with closing(sqlite3.connect(path)) as conn:
            inventory = Inventory(conn)
            if expected == 2:
                inventory.add_product("TEA", "Trà")
            assert inventory.receive("TEA", 2).quantity == expected
