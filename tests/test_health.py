from fastapi.testclient import TestClient


def test_health_ok(client: TestClient):
    """
    Проверка эндпойнта доступности сервиса.
    """
    r = client.get("/status/check_availability")
    assert r.status_code == 200
    assert r.json() == {"available": True}
