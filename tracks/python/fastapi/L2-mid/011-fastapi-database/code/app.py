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
