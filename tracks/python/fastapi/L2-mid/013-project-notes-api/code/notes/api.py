from collections.abc import AsyncIterator, Iterator
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Query, Request
from fastapi.responses import JSONResponse
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from notes.models import Note
from notes.schemas import NoteCreate, NoteOut, NotePage, NoteUpdate
from notes.service import NoteNotFound, NoteService

router = APIRouter(prefix="/notes", tags=["notes"])


def get_service(request: Request) -> Iterator[NoteService]:
    with Session(request.app.state.engine) as session:
        yield NoteService(session)


ServiceDep = Annotated[NoteService, Depends(get_service)]


@router.post("", status_code=201, response_model=NoteOut)
def create_note(data: NoteCreate, service: ServiceDep) -> Note:
    return service.create(data.model_dump(), datetime.now(UTC))


@router.get("")
def list_notes(
    service: ServiceDep,
    q: Annotated[str | None, Query(max_length=100)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> NotePage:
    notes, total = service.list(q, limit, offset)
    return NotePage(items=[NoteOut.model_validate(note) for note in notes], total=total, limit=limit, offset=offset)


@router.get("/{note_id}", response_model=NoteOut)
def get_note(note_id: int, service: ServiceDep) -> Note:
    return service.get(note_id)


@router.patch("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, data: NoteUpdate, service: ServiceDep) -> Note:
    return service.update(note_id, data.model_dump(exclude_unset=True))


@router.delete("/{note_id}", status_code=204)
def delete_note(note_id: int, service: ServiceDep) -> None:
    service.delete(note_id)


def note_not_found(request: Request, error: Exception) -> JSONResponse:
    return JSONResponse({"detail": f"không có ghi chú {error}"}, status_code=404)


def create_app(database_url: str = "sqlite:///notes.db") -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.engine = create_engine(database_url)
        yield
        app.state.engine.dispose()

    app = FastAPI(title="Notes", lifespan=lifespan)
    app.include_router(router)
    app.add_exception_handler(NoteNotFound, note_not_found)
    return app
