---
title: "FastAPI với database: mỗi request một session"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L2-mid/009-dependency-injection
  - tracks/python/fastapi/L2-mid/010-sqlalchemy-orm
status: verified
scene3d: null
sources:
  - https://fastapi.tiangolo.com/tutorial/sql-databases/
  - https://fastapi.tiangolo.com/advanced/events/
  - https://docs.sqlalchemy.org/en/21/orm/session_basics.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tạo engine khi ứng dụng khởi động, và đóng khi tắt.
2. Cấp cho mỗi request một session bằng dependency có `yield`.
3. Đổi lỗi của cơ sở dữ liệu thành mã HTTP đúng.
4. Test API trên một cơ sở dữ liệu tạm.

# Giải thích

Bài 009 có dependency, bài 010 có session. Ghép lại cần trả lời: **cái gì sống bao lâu?**

| Thứ | Sống | Tạo ở đâu |
|---|---|---|
| Engine | suốt đời ứng dụng | `lifespan` |
| Session | một request | dependency `get_session` |
| Đối tượng ORM | trong session | trong endpoint |
| Model Pydantic | ra tới client | FastAPI tạo từ đối tượng ORM |

`lifespan` là một context manager: phần trước `yield` chạy khi ứng dụng khởi động, phần sau chạy khi tắt.

## Nhà máy tạo ứng dụng

`create_app(database_url)` thay cho biến `app` toàn cục. Test gọi nó với một file tạm; máy chủ gọi nó với địa chỉ thật. Hai nơi không bao giờ đụng dữ liệu của nhau.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): API sản phẩm

`database.py`:

```python
# module: engine, session per request, and the table
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy import CheckConstraint, String, create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"
    __table_args__ = (CheckConstraint("stock >= 0"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    stock: Mapped[int]


def make_engine(url: str) -> Engine:
    engine = create_engine(url)
    if engine.dialect.name == "sqlite":
        event.listen(engine, "connect", lambda connection, record: connection.execute("PRAGMA foreign_keys = ON"))
    return engine


def get_session(request: Request) -> Iterator[Session]:
    with Session(request.app.state.engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
```

`app.py`:

```python
# module: the API
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError

from database import Base, Product, SessionDep, make_engine


class ProductIn(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=80)]
    stock: Annotated[int, Field(ge=0)] = 0


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    stock: int


def create_app(database_url: str = "sqlite:///shop.db") -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.engine = make_engine(database_url)
        Base.metadata.create_all(app.state.engine)
        yield
        app.state.engine.dispose()

    app = FastAPI(lifespan=lifespan)

    @app.post("/products", status_code=201, response_model=ProductOut)
    def create_product(data: ProductIn, session: SessionDep) -> Product:
        product = Product(**data.model_dump())
        session.add(product)
        try:
            session.commit()
        except IntegrityError as error:
            raise HTTPException(409, f"đã có sản phẩm {data.name}") from error
        return product

    @app.get("/products", response_model=list[ProductOut])
    def list_products(session: SessionDep, limit: int = 20) -> list[Product]:
        return list(session.scalars(select(Product).order_by(Product.id).limit(min(limit, 100))))

    @app.get("/products/{product_id}", response_model=ProductOut)
    def get_product(product_id: int, session: SessionDep) -> Product:
        product = session.get(Product, product_id)
        if product is None:
            raise HTTPException(404, "không có sản phẩm này")
        return product

    @app.post("/products/{product_id}/sell", response_model=ProductOut)
    def sell(product_id: int, session: SessionDep, quantity: int = 1) -> Product:
        product = get_product(product_id, session)
        sold = session.execute(
            update(Product)
            .where(Product.id == product_id, Product.stock >= quantity, quantity > 0)
            .values(stock=Product.stock - quantity)
        )
        if sold.rowcount == 0:
            raise HTTPException(409, "không đủ hàng")
        session.commit()
        return product

    return app
```

Lý do của từng quyết định:

- **Endpoint tự `commit`**, còn `get_session` chỉ mở và đóng. Đọc endpoint là biết dữ liệu được chốt ở dòng nào.
- **Bắt `IntegrityError` khi trùng tên** thay vì hỏi trước "đã có chưa?". Hỏi trước rồi mới thêm thì hai request cùng lúc vẫn lọt.
- `from_attributes=True` cho phép `ProductOut` đọc từ đối tượng ORM.
- `sell` kiểm tra và trừ kho trong **một** câu `UPDATE` (`database/core#025`).
- Các endpoint là `def` thường, vì SQLAlchemy ở đây chặn luồng. FastAPI chạy chúng trong nhóm luồng riêng; bài 014 giải thích.

`demo.py`:

```python
import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from app import create_app

with tempfile.TemporaryDirectory() as folder:
    url = f"sqlite:///{Path(folder) / 'shop.db'}"
    with TestClient(create_app(url)) as client:
        print(client.post("/products", json={"name": "Trà", "stock": 2}).json())
        print(client.post("/products", json={"name": "Trà"}).status_code, client.get("/products/9").status_code)
        print(client.post("/products/1/sell?quantity=2").json(), client.post("/products/1/sell").json())
    with TestClient(create_app(url)) as client:
        print("after a restart:", client.get("/products").json())
```

```
{'id': 1, 'name': 'Trà', 'stock': 2}
409 404
{'id': 1, 'name': 'Trà', 'stock': 0} {'detail': 'không đủ hàng'}
after a restart: [{'id': 1, 'name': 'Trà', 'stock': 0}]
```

Dữ liệu còn nguyên sau khi khởi động lại, vì nó nằm trong file.

## Cùng làm (We Do): đổi tên sản phẩm

```python
@app.patch("/products/{product_id}", response_model=ProductOut)
def rename(product_id: int, data: RenameIn, session: SessionDep) -> Product:
    product = get_product(product_id, session)
    product.name = ____
    try:
        ____
    except IntegrityError as error:
        raise HTTPException(____, "tên đã được dùng") from error
    return product
```

Gợi ý: có cần `session.add(product)` không? Ai đang theo dõi `product`?

Đáp án: `data.name`, `session.commit()`, `409`. Không cần `add`: đối tượng lấy từ session đã được theo dõi.

## Tự làm (You Do)

1. Thêm `DELETE /products/{id}` trả về 204, và 404 nếu không có.
2. Thêm lọc `GET /products?q=trà` bằng `contains(..., autoescape=True)`.
3. Viết test: 12 người mua cùng lúc khi chỉ còn 5 món. Sau đó đổi `sell` thành "đọc rồi trừ" và xem test nói gì.

Lời giải bài 3 nằm trong `test_app.py`:

```python
from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi.testclient import TestClient

from app import create_app


@pytest.fixture
def client(tmp_path):
    with TestClient(create_app(f"sqlite:///{tmp_path / 'test.db'}")) as client:
        yield client


@pytest.fixture
def tea(client):
    return client.post("/products", json={"name": "Trà", "stock": 5}).json()


def test_create_and_read(client, tea):
    assert client.get(f"/products/{tea['id']}").json() == {"id": 1, "name": "Trà", "stock": 5}


def test_duplicate_name_leaves_the_app_usable(client, tea):
    assert client.post("/products", json={"name": "Trà"}).status_code == 409
    assert len(client.get("/products").json()) == 1


@pytest.mark.parametrize(("quantity", "status", "left"), [(5, 200, 0), (6, 409, 5), (0, 409, 5), (-1, 409, 5)])
def test_sell(client, tea, quantity, status, left):
    assert client.post(f"/products/1/sell?quantity={quantity}").status_code == status
    assert client.get("/products/1").json()["stock"] == left


def test_concurrent_sales_never_oversell(client, tea):
    with ThreadPoolExecutor(8) as pool:
        statuses = list(pool.map(lambda _: client.post("/products/1/sell").status_code, range(12)))
    assert sorted(statuses) == [200] * 5 + [409] * 7
    assert client.get("/products/1").json()["stock"] == 0
```

`TestClient` phải dùng trong `with`, nếu không `lifespan` không chạy và `app.state.engine` không tồn tại.

# Lỗi hay gặp

1. **Trả đối tượng ORM ra ngoài mà không có `response_model`.** Mọi cột đều lộ, gồm cả cột bạn thêm sau này.
2. **Tạo engine trong từng request.** Mỗi lần mở kết nối lại từ đầu, và số kết nối tăng tới khi cơ sở dữ liệu từ chối.
3. **`create_all` trên máy chủ thật.** Nó chỉ tạo bảng còn thiếu, không sửa bảng đã có. Dùng migration (bài 012).
4. **Trả 500 cho lỗi trùng tên.** Người gọi không biết phải làm gì. Trùng là 409, không tìm thấy là 404, sai dạng là 422.
5. **Đọc rồi mới ghi khi có tranh chấp.** Xem bài tập 3.
6. **Test dùng chung `shop.db` với lúc phát triển.** Test xóa mất dữ liệu của bạn, hoặc hỏng vì dữ liệu cũ.

# Tóm tắt

- Engine theo ứng dụng, session theo request.
- `create_app(url)` giúp test có cơ sở dữ liệu riêng.
- Endpoint quyết định lúc `commit`; lỗi ràng buộc thành 409.
- `response_model` là hàng rào giữa bảng và client.

Bài tiếp theo: `012-alembic-migrations`, đổi bảng khi đã có dữ liệu.
