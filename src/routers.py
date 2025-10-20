from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from src.auth import (
    create_access_token,
    get_current_user,
    get_password_hash,
    verify_password,
)
from src.models import Note, User
from src.schemas import (
    AvailabilityResponse,
    CreateNoteSchema,
    ListNoteSchema,
    Token,
    UserCreate,
)

health_router = APIRouter(tags=["Service"])
notes_router = APIRouter(tags=["Notes"])
auth_router = APIRouter(tags=["Auth"])


@auth_router.post("/register/", status_code=status.HTTP_201_CREATED)
async def register_user(
    user: UserCreate,
    session: Annotated[AsyncSession, Depends(get_db)],
):
    """Регистрирует нового пользователя"""
    hashed_password = get_password_hash(user.password)
    new_user = User(username=user.username, hashed_password=hashed_password)
    session.add(new_user)
    await session.commit()
    return {"message": "User created successfully"}


@auth_router.post("/token/", response_model=Token)
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: Annotated[AsyncSession, Depends(get_db)],
):
    """Аутентифицирует пользователя и возвращает токен"""
    result = await session.execute(
        select(User).where(User.username == form_data.username),
    )
    user = result.scalars().first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


@notes_router.post("/notes/", status_code=status.HTTP_201_CREATED)
async def create_note(
    note: CreateNoteSchema,
    session: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    """Создаёт новую заметку"""
    new_note = Note(body=note.body, owner_id=current_user.user_id)
    session.add(new_note)
    await session.commit()


@notes_router.get("/notes/", response_model=ListNoteSchema)
async def get_notes(
    session: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    """Возвращает заметки пользователя"""
    result = await session.execute(
        select(Note).where(Note.owner_id == current_user.user_id)
    )
    return {"notes": result.scalars().all()}


@health_router.get(
    "/status/check_availability",
    response_model=AvailabilityResponse,
)
async def get_health_check():
    """Проверяет доступность сервиса."""
    return AvailabilityResponse()
