powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv sync --all-extras
call venv/Scripts/activate
pytest
uvicorn src.main:app --reload
