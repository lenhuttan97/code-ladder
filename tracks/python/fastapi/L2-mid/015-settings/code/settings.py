# module: typed configuration
from functools import lru_cache
from typing import Annotated, Literal, Self

from pydantic import Field, HttpUrl, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SHOP_", env_file=".env", extra="ignore")

    environment: Literal["development", "production"] = "development"
    database_url: str = "sqlite:///shop.db"
    payment_url: HttpUrl
    payment_key: SecretStr
    page_size: Annotated[int, Field(ge=1, le=100)] = 20
    allowed_origins: list[str] = []

    @model_validator(mode="after")
    def production_needs_a_real_database(self) -> Self:
        if self.environment == "production" and self.database_url.startswith("sqlite"):
            raise ValueError("production không được dùng SQLite")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
