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

Запуск через Docker:

```bash
docker build -t devnotes . && docker run -p 8000:8000 --env-file ./.env -it devnotes
```

## Формат ошибок

Все ошибки — JSON-обёртка:

```json
{
  "error": { "code": "not_found", "message": "item not found" }
}
```

См. также: `SECURITY.md`, `.pre-commit-config.yaml`, `.github/workflows/ci.yml`.
