from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from bookmarks.models import Bookmark, Tag


class BookmarkError(Exception):
    pass


class DuplicateUrl(BookmarkError):
    pass


class TooManyTags(BookmarkError):
    pass


class BookmarkService:
    def __init__(self, session: Session, max_tags: int) -> None:
        self._session = session
        self._max_tags = max_tags

    def add(self, url: str, title: str, tags: list[str]) -> Bookmark:
        if len(tags) > self._max_tags:
            raise TooManyTags(f"tối đa {self._max_tags} nhãn")
        bookmark = Bookmark(url=url, title=title, tags=self._tags(tags))
        self._session.add(bookmark)
        try:
            self._session.commit()
        except IntegrityError as error:
            self._session.rollback()
            raise DuplicateUrl(url) from error
        return bookmark

    def list(self, tag: str | None, limit: int, offset: int) -> Sequence[Bookmark]:
        statement = select(Bookmark).options(selectinload(Bookmark.tags)).order_by(Bookmark.id.desc())
        if tag:
            statement = statement.where(Bookmark.tags.any(Tag.name == tag))
        return self._session.scalars(statement.limit(limit).offset(offset)).all()

    def get(self, bookmark_id: int) -> Bookmark | None:
        return self._session.get(Bookmark, bookmark_id)

    def _tags(self, names: list[str]) -> list[Tag]:
        known = {tag.name: tag for tag in self._session.scalars(select(Tag).where(Tag.name.in_(names)))}
        return [known.get(name) or Tag(name=name) for name in names]
