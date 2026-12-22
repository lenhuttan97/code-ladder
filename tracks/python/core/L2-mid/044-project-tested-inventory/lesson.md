---
title: "Mini-project: quản lý kho có test, log và SQLite"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/038-type-hints
  - tracks/python/core/L2-mid/039-dataclasses
  - tracks/python/core/L2-mid/040-pytest-basics
  - tracks/python/core/L2-mid/041-fixtures-and-parametrize
  - tracks/python/core/L2-mid/042-logging
  - tracks/python/core/L2-mid/043-sqlite3-from-python
status: verified
scene3d: null
sources:
  - https://docs.pytest.org/en/stable/getting-started.html
  - https://docs.pytest.org/en/stable/how-to/logging.html
  - https://docs.python.org/3/library/sqlite3.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng một ứng dụng nhỏ từ dataclass, SQLite và logging, có type hint.
2. Bảo đảm số lượng tồn và lịch sử không bao giờ lệch nhau.
3. Thiết kế một nhóm lỗi để nơi gọi bắt được đúng mức mình cần.
4. Viết bộ test có cả ranh giới, lỗi, log và khởi động lại chương trình.

# Giải thích

Dự án ghép các bài 038 tới 043. Yêu cầu từ một cửa hàng:

1. Thêm sản phẩm, nhập kho, xuất kho.
2. Không bao giờ xuất quá số đang có.
3. Mỗi thay đổi để lại một dòng lịch sử.
4. Còn tới mức cảnh báo thì ghi log.

## Quyết định trước khi viết

- **Dataclass `Product`** chỉ là ảnh chụp dữ liệu, bất biến. Số lượng thật nằm trong cơ sở dữ liệu.
- **Lớp `Inventory`** là nơi duy nhất chứa SQL (bài 043) và nhận kết nối từ ngoài.
- **Lỗi** có một lớp cha chung. Màn hình bắt `InventoryError` cho mọi trường hợp đã lường trước, còn nơi cần xử lý riêng thì bắt `NotEnoughStock`.
- **Hai lớp bảo vệ** cho số lượng: điều kiện trong câu `UPDATE`, và `CHECK (quantity >= 0)` trong lược đồ.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): `inventory.py`

```python
# module: the library
"""Stock keeping: every change is one transaction and leaves a movement record."""
import logging
import sqlite3
from dataclasses import dataclass

logger = logging.getLogger(__name__)

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 0 CHECK (quantity >= 0),
    low_mark INTEGER NOT NULL DEFAULT 0 CHECK (low_mark >= 0)
);
CREATE TABLE IF NOT EXISTS movements (
    id INTEGER PRIMARY KEY,
    sku TEXT NOT NULL REFERENCES products (sku),
    change INTEGER NOT NULL CHECK (change <> 0),
    reason TEXT NOT NULL
);
"""


class InventoryError(Exception):
    """Base class, so callers can catch every expected failure at once."""


class UnknownProduct(InventoryError):
    pass


class DuplicateProduct(InventoryError):
    pass


class NotEnoughStock(InventoryError):
    def __init__(self, sku: str, wanted: int, available: int) -> None:
        super().__init__(f"{sku}: cần {wanted}, còn {available}")
        self.available = available


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    quantity: int = 0
    low_mark: int = 0

    @property
    def is_low(self) -> bool:
        return self.quantity <= self.low_mark


class Inventory:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(SCHEMA)

    def add_product(self, sku: str, name: str, low_mark: int = 0) -> Product:
        try:
            with self._conn:
                self._conn.execute("INSERT INTO products (sku, name, low_mark) VALUES (?, ?, ?)", (sku, name, low_mark))
        except sqlite3.IntegrityError as error:
            if error.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_PRIMARYKEY:
                raise DuplicateProduct(sku) from error
            raise
        return Product(sku, name, low_mark=low_mark)

    def get(self, sku: str) -> Product:
        row = self._conn.execute(
            "SELECT sku, name, quantity, low_mark FROM products WHERE sku = ?", (sku,)
        ).fetchone()
        if row is None:
            raise UnknownProduct(sku)
        return Product(*row)

    def receive(self, sku: str, amount: int) -> Product:
        return self._move(sku, self._positive(amount), "receive")

    def ship(self, sku: str, amount: int) -> Product:
        return self._move(sku, -self._positive(amount), "ship")

    def low_stock(self) -> list[Product]:
        rows = self._conn.execute(
            "SELECT sku, name, quantity, low_mark FROM products WHERE quantity <= low_mark ORDER BY sku"
        )
        return [Product(*row) for row in rows]

    def history(self, sku: str) -> list[tuple[int, str]]:
        return self._conn.execute(
            "SELECT change, reason FROM movements WHERE sku = ? ORDER BY id", (sku,)
        ).fetchall()

    def _move(self, sku: str, change: int, reason: str) -> Product:
        with self._conn:
            updated = self._conn.execute(
                "UPDATE products SET quantity = quantity + ? WHERE sku = ? AND quantity + ? >= 0", (change, sku, change)
            )
            if updated.rowcount == 0:
                raise NotEnoughStock(sku, -change, self.get(sku).quantity)
            self._conn.execute("INSERT INTO movements (sku, change, reason) VALUES (?, ?, ?)", (sku, change, reason))
        product = self.get(sku)
        logger.info("%s sku=%s change=%+d quantity=%d", reason, sku, change, product.quantity)
        if product.is_low:
            logger.warning("low stock sku=%s quantity=%d", sku, product.quantity)
        return product

    @staticmethod
    def _positive(amount: int) -> int:
        if amount <= 0:
            raise ValueError(f"amount must be positive, got {amount}")
        return amount
```

Lý do của những chỗ đáng chú ý:

- `receive` và `ship` cùng đi qua `_move`. Quy tắc và lịch sử viết một lần.
- `UPDATE ... AND quantity + ? >= 0` vừa kiểm tra vừa sửa trong một lệnh. Đọc trước rồi mới sửa thì hai người cùng lúc có thể cùng lấy món cuối cùng (`database/core#025`).
- `rowcount == 0` có hai nguyên nhân: không có sản phẩm, hoặc không đủ hàng. Gọi `self.get(sku)` sẽ tự ném `UnknownProduct` trong trường hợp đầu.
- `with self._conn` bao cả hai lệnh ghi, nên chúng cùng thành công hoặc cùng bị hủy.
- Ghi log **sau khi** giao dịch đã chốt. Ghi trước thì log có thể kể về một việc đã bị hủy.

Dùng thử (`demo.py`):

```python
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
```

```
INFO receive sku=TEA change=+10 quantity=10
INFO ship sku=TEA change=-6 quantity=4
WARNING low stock sku=TEA quantity=4
NotEnoughStock: TEA: cần 9, còn 4
UnknownProduct: CAKE
sắp hết: ['Trà']
lịch sử: [(10, 'receive'), (-6, 'ship')]
```

## Cùng làm (We Do): test cảnh báo đúng ranh giới

Mức cảnh báo của trà là 5, đang có 10. Fixture `caplog` của pytest giữ lại các bản ghi log:

```python
def test_low_stock_is_logged_at_the_mark(inventory, tea, caplog):
    inventory.ship("TEA", ____)          # 6 left
    assert caplog.records == ____
    inventory.ship("TEA", ____)          # exactly 5 left
    assert [record.message for record in caplog.records] == [____]
```

Gợi ý: mặc định `caplog` chỉ giữ từ mức `WARNING`. Các bản ghi `INFO` có nằm trong đó không?

Đáp án: `4`, `[]`, `1`, `"low stock sku=TEA quantity=5"`.

## Tự làm (You Do)

1. Viết các test còn lại **trước khi** xem lời giải: xuất hết sạch, xuất quá một món, sản phẩm không tồn tại, số lượng 0 và âm, thêm trùng mã.
2. Chứng minh rằng nếu ghi lịch sử thất bại thì số lượng cũng không đổi. Làm sao để việc ghi lịch sử thất bại trong test?
3. Thêm `stocktake(sku, counted)`: kiểm kê thực tế, ghi lại phần chênh lệch với lý do `"stocktake"`. Không chênh lệch thì không ghi gì.
4. Viết giao diện dòng lệnh nhỏ bằng `argparse`: `python cli.py ship TEA 3`.

`conftest.py`:

```python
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
```

`test_inventory.py`:

```python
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
```

- `caught.value` là chính đối tượng lỗi, nên đọc được thuộc tính `available`.
- Bài 2: xóa bảng `movements` làm lệnh thứ hai hỏng. Test này động vào `_conn` bên trong lớp; đó là ngoại lệ chấp nhận được để dựng một sự cố khó tạo ra bằng cách khác.
- `test_data_survives_a_restart` dùng file thật. Mọi test kia dùng `:memory:`, nên quên `commit` sẽ không lộ ra ở đó.

# Lỗi hay gặp

1. **Chỉ test `pytest.raises` khi từ chối.** Hàm có thể ném lỗi **sau khi** đã trừ kho. Luôn kiểm tra dữ liệu còn nguyên.
2. **Ghi lịch sử ở giao dịch khác.** Mất điện ở giữa là số lượng và lịch sử lệch nhau mãi.
3. **Bắt `sqlite3.IntegrityError` rồi gọi mọi thứ là "trùng mã".** `low_mark` âm cũng gây lỗi này. Kiểm tra `sqlite_errorcode`, và có test cho cả hai.
4. **So nguyên câu log ở mức `INFO` trong mọi test.** Đổi một chữ là hỏng mười test. Chỉ kiểm tra log khi nó **là yêu cầu**, như cảnh báo ở đây.
5. **Lưu `quantity` trong đối tượng Python rồi tự cộng trừ.** Người khác đổi trong cơ sở dữ liệu thì bản trong bộ nhớ đã cũ.

# Tóm tắt

- Dữ liệu bất biến, một lớp giữ SQL, kết nối đưa từ ngoài vào.
- Kiểm tra và thay đổi trong cùng một câu lệnh, cùng một giao dịch với lịch sử.
- Một lớp lỗi cha cho mọi lỗi đã lường trước.
- Test ranh giới, test "không có gì thay đổi", và ít nhất một test với file thật.

Bài tiếp theo: `045-pyproject-toml`, đóng gói dự án để người khác cài được.
