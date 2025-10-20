# secdev_notes

Backend for the new "RooNotes" application.

## Паспорт студента

- **ФИО:** Ланин Георгий Михайлович
- **Группа:** МСПИН241
- **Контакт:** `gmlanin@edu.hse.ru` / `@LaninGM`

## Стек

- Python 3.14+
- FastAPI + Uvicorn
- PostgreSQL 17
- pytest для автотестов

## Launch

Если вам понадобится, не забываем сделать "chmod +x oneliner.sh".

Запуск на linux/MacOS

```bash
./oneliner.sh
```

Запуск на Windows (через powershell)

```bash
bash winliner.sh
```

Запуск через Docker Compose:

```bash
docker compose up --build
```

## Формат ошибок

Все ошибки — JSON-обёртка:

```json
{
  "error": { "code": "not_found", "message": "item not found" }
}
```

См. также: `SECURITY.md`, `.pre-commit-config.yaml`, `.github/workflows/ci.yml`.

## CI/CD

The project includes a CI/CD pipeline using GitHub Actions. The workflow is defined in `.github/workflows/ci.yml` and is triggered on every push or pull request to the `main` branch.

The pipeline performs the following steps:

1.  Sets up the Python environment.
2.  Caches and installs dependencies.
3.  Initializes the database.
4.  Runs the test suite using `pytest`.
5.  Uploads the test report as a build artifact.
