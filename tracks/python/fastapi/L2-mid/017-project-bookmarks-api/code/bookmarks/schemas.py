from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator

TagName = Annotated[str, Field(pattern=r"^[a-z0-9-]{1,30}$")]


class BookmarkIn(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    url: HttpUrl
    title: Annotated[str, Field(min_length=1, max_length=200)]
    tags: list[TagName] = []

    @field_validator("tags")
    @classmethod
    def unique_tags(cls, tags: list[str]) -> list[str]:
        return sorted(set(tags))


class BookmarkOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    url: str
    title: str
    tags: list[str]

    @field_validator("tags", mode="before")
    @classmethod
    def names(cls, tags: list[object]) -> list[str]:
        return [getattr(tag, "name", tag) for tag in tags]
