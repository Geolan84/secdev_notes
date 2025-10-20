import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from src.main import app

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@pytest.fixture
def client():
    """
    Создаёт клиент для обращения к API внутри теста.
    """
    return TestClient(app)
