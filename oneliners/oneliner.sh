curl -LsSf https://astral.sh/uv/install.sh | sh
uv sync --all-extras
source .venv/bin/activate
pytest -q
uvicorn src.main:app --reload
