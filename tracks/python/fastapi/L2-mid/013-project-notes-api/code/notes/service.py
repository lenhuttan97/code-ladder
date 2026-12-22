from collections.abc import Sequence
from datetime import datetime

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from notes.models import Note


class NoteNotFound(Exception):
    pass


class NoteService:
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, values: dict[str, object], now: datetime) -> Note:
        note = Note(**values, created_at=now)
        self._session.add(note)
        self._session.commit()
        return note

    def get(self, note_id: int) -> Note:
        note = self._session.get(Note, note_id)
        if note is None:
            raise NoteNotFound(note_id)
        return note

    def list(self, text: str | None, limit: int, offset: int) -> tuple[Sequence[Note], int]:
        matches = select(Note)
        if text:
            matches = matches.where(or_(
                Note.title.icontains(text, autoescape=True), Note.body.icontains(text, autoescape=True)
            ))
        total = self._session.scalar(select(func.count()).select_from(matches.subquery())) or 0
        page = matches.order_by(Note.pinned.desc(), Note.id.desc()).limit(limit).offset(offset)
        return self._session.scalars(page).all(), total

    def update(self, note_id: int, changes: dict[str, object]) -> Note:
        note = self.get(note_id)
        for name, value in changes.items():
            setattr(note, name, value)
        self._session.commit()
        return note

    def delete(self, note_id: int) -> None:
        self._session.delete(self.get(note_id))
        self._session.commit()
