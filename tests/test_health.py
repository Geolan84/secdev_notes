import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_ok(client: AsyncClient):
    """
    Проверка эндпойнта доступности сервиса.
    """
    r = await client.get("/status/check_availability")
    assert r.status_code == 200
    assert r.json() == {"available": True}
