import os

DB_NAME = os.environ.get("DB_NAME")
DB_URL = f"sqlite+aiosqlite:///./{DB_NAME}.db"
JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY")
