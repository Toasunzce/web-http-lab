# Notes API

## Запуск с локальным Postgres

1. Создать базу и таблицы:
   ```
   psql -U postgres -c "CREATE DATABASE notes_db;"
   psql -U postgres -d notes_db -f savings.sql
   ```
2. Скопировать `.env.example` в `.env` и поправить `DATABASE_URL` (пользователь, пароль, порт).
3. Установить зависимости и запустить:
   ```
   python -m venv .venv
   .venv\Scripts\activate        # Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   fastapi dev src/main.py
   ```
4. Документация: http://127.0.0.1:8000/docs
