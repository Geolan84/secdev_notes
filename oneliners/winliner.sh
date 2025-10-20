powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv sync
call venv/Scripts/activate
uvicorn src.main:app --reload