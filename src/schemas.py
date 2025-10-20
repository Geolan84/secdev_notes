from datetime import datetime

from pydantic import BaseModel, Field


class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str


class User(UserBase):
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class AvailabilityResponse(BaseModel):
    available: bool = True


class CreateNoteSchema(BaseModel):
    body: str = Field(..., max_length=1000)


class NoteSchema(BaseModel):
    note_id: int = Field(...)
    body: str = Field(...)
    created_at: datetime = Field(...)


class ListNoteSchema(BaseModel):
    notes: list[NoteSchema] = Field(default_factory=list)
