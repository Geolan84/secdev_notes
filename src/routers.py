from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from src.models import Note
from src.schemas import AvailabilityResponse, CreateNoteSchema, ListNoteSchema

health_router = APIRouter(tags=["Service"])

notes_router = APIRouter(tags=["Notes"])


@notes_router.post("/notes/", status_code=status.HTTP_201_CREATED)
async def create_note(
    note: CreateNoteSchema,
    session: Annotated[AsyncSession, Depends(get_db)],
):
    """Создаёт новую заметку"""
    user = Note(body=note.body)
    session.add(user)
    await session.commit()


@notes_router.get("/notes/", response_model=ListNoteSchema)
async def get_notes(session: Annotated[AsyncSession, Depends(get_db)]):
    """Возвращает заметки пользователя"""
    result = await session.execute(select(Note))
    return {"notes": result.scalars().all()}


@health_router.get(
    "/status/check_availability",
    response_model=AvailabilityResponse,
)
async def get_health_check():
    """Проверяет доступность сервиса."""
    return AvailabilityResponse()
