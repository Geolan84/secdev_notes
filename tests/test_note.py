import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_note_success(client: AsyncClient):
    """Проверяет успешное создание заметки."""
    response = await client.post("/notes/", json={"body": "Test note"})
    assert response.status_code == 201


@pytest.mark.asyncio
async def test_create_note_body_too_long(client: AsyncClient):
    """Проверяет, что создание заметки со слишком длинным телом завершается ошибкой."""
    long_body = "a" * 1001
    response = await client.post("/notes/", json={"body": long_body})
    assert response.status_code == 422  # Unprocessable Entity


@pytest.mark.asyncio
async def test_create_note_missing_body(client: AsyncClient):
    """Проверяет, что создание заметки с отсутствующим телом завершается ошибкой."""
    response = await client.post("/notes/", json={})
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_get_notes_initially_empty(client: AsyncClient):
    """Проверяет, что список заметок изначально пуст."""
    response = await client.get("/notes/")
    assert response.status_code == 200
    assert response.json() == {"notes": []}


@pytest.mark.asyncio
async def test_get_notes_after_creation(client: AsyncClient):
    """Проверяет, что созданная заметка появляется в списке заметок."""
    await client.post("/notes/", json={"body": "First note"})
    response = await client.get("/notes/")
    assert response.status_code == 200
    data = response.json()
    assert len(data["notes"]) == 1
    assert data["notes"][0]["body"] == "First note"


@pytest.mark.asyncio
async def test_get_multiple_notes(client: AsyncClient):
    """Проверяет, что возвращаются все созданные заметки."""
    await client.post("/notes/", json={"body": "Note 1"})
    await client.post("/notes/", json={"body": "Note 2"})

    response = await client.get("/notes/")
    assert response.status_code == 200
    data = response.json()
    assert len(data["notes"]) == 2

    bodies = {note["body"] for note in data["notes"]}
    assert "Note 1" in bodies
    assert "Note 2" in bodies
