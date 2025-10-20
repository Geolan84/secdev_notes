# DV

## 1) Воспроизводимость локальной сборки и тестов (DV1)

- **Одна команда для сборки/тестов:**

  ```bash
  ./oneliner.sh
  ```

- **Версии инструментов (фиксация):**

  ```bash
  python --version # 3.14
  pip freeze > EVIDENCE/pip-freeze.txt
  ```

- **Описание шагов:**
  1. Клонировать репозиторий.
  2. Создать и активировать виртуальное окружение.
  3. Установить зависимости: `pip install -e .`
  4. Запустить тесты: `pytest`

---

## 2) Контейнеризация (DV2)

- **Dockerfile:** `Dockerfile` (multi-stage)
- **Сборка/запуск локально:**

  ```bash
  docker compose up --build
  ```

  _Healthcheck настроен в `docker-compose.yml`._

- **(Опционально) docker-compose:** `docker-compose.yml` - один сервис `backend`.

---

## 3) CI: базовый pipeline и стабильный прогон (DV3)

- **Платформа CI:** GitHub Actions
- **Файл конфига CI:** `.github/workflows/ci.yml`
- **Стадии (минимум):** checkout → deps → build → test → package
- **Фрагмент конфигурации (ключевые шаги):**

  ```yaml
  jobs:
    build:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v3
        - name: Set up Python
          uses: actions/setup-python@v4
          with:
            python-version: "3.14"
        - name: Install dependencies
          run: |
            python -m pip install --upgrade pip
            pip install -e .
        - name: Run tests
          run: |
            pytest --junitxml=EVIDENCE/S08/test-report.xml
        - name: Upload artifacts
          if: always()
          uses: actions/upload-artifact@v4
          with:
            name: evidence-s08
            path: EVIDENCE/S08/**
  ```

- **Стабильность:** Последние запуски зелёные.
- **Ссылка/копия лога прогона:** `EVIDENCE/S08/ci-run.txt`

---

## 4) Артефакты и логи конвейера (DV4)

| Артефакт/лог                    | Путь в `EVIDENCE/`            | Комментарий                         |
| ------------------------------- | ----------------------------- | ----------------------------------- |
| Лог успешной сборки/тестов (CI) | `EVIDENCE/S08/ci-run.txt`     | URL рана                            |
| Локальный лог сборки (опц.)     | `EVIDENCE/S07/build.log`      | лог сборки Docker-образа            |
| Описание результата сборки      | `EVIDENCE/S07/image-size.txt` | размер Docker-образа                |
| Freeze/версии инструментов      | `EVIDENCE/pip-freeze.txt`     | Зафиксированные версии зависимостей |

---

## 5) Секреты и переменные окружения (DV5 - гигиена, без сканеров)

- **Шаблон окружения:** добавлен файл `/.env.example` со списком переменных (без значений)
- **Хранение и передача в CI:**
  - секреты лежат в настройках репозитория/организации (**masked**),
  - в pipeline они **не печатаются** в явном виде.
- **Пример использования секрета в job (адаптируйте):**

  ```yaml
  - name: Init DB
    run: python -c "from database import init_models; import asyncio; asyncio.run(init_models())"
    env:
      DB_NAME: "test.db"
      SECRET_KEY: ${{ secrets.SECRET_KEY }}
  ```

- **Быстрая проверка отсутствия секретов в коде (любой простой способ):**

  ```bash
  git grep -nE 'AKIA|SECRET|token=|password=' > EVIDENCE/grep-secrets.txt || true
  ```

- **Памятка по ротации:** Секреты хранятся в GitHub Secrets. При утечке или компрометации, новый секрет должен быть сгенерирован и обновлен в настройках репозитория.

---

## 6) Индекс артефактов DV

| Тип     | Файл в `EVIDENCE/`   | Дата/время         | Коммит/версия | Runner/OS    |
| ------- | -------------------- | ------------------ | ------------- | ------------ |
| CI-лог  | `S08/ci-run.txt`     | `2025-10-20 21:10` | `4eb8255`     | `gha-ubuntu` |
| Лок.лог | `S07/build.log`      | `2025-10-20 20:55` | `4eb8255`     | `local`      |
| Package | `S07/image-size.txt` | `2025-10-20 20:55` | `4eb8255`     | -            |
| Freeze  | `pip-freeze.txt`     | `2025-10-20 21:09` | `4eb8255`     | -            |
| Grep    | `grep-secrets.txt`   | `2025-10-20 21:09` | `4eb8255`     | -            |
