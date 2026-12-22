from typing import Annotated

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="BOOKMARKS_", env_file=".env", extra="ignore")

    database_url: str = "sqlite:///bookmarks.db"
    api_token: Annotated[SecretStr, Field(min_length=16)]
    max_tags: Annotated[int, Field(ge=1, le=50)] = 5
    check_timeout: Annotated[float, Field(gt=0, le=30)] = 3.0
