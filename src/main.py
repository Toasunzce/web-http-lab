import os

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from psycopg.rows import dict_row
from pydantic import BaseModel, Field

# Читаем .env из корня проекта (на уровень выше src/)
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/notes_db",
)

app = FastAPI(title="Notes API", version="0.1.0")


def get_conn():
    # dict_row: строки приходят как словари, а не кортежи, поэтому JSON получается с именами полей
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=80)
    content: str = Field(..., min_length=1, max_length=500)


@app.get("/health")
def health():
    # Заодно проверяет, что локальный Postgres доступен
    try:
        with get_conn() as conn:
            conn.execute("SELECT 1;")
    except psycopg.OperationalError as e:
        raise HTTPException(status_code=503, detail=f"Database unavailable: {e}")
    return {"status": "ok"}


@app.get("/hello")
def hello():
    return {"message": "Hello from Notes API"}


@app.get("/notes")
def get_notes():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, title, content FROM notes ORDER BY id;")
            return cur.fetchall()


@app.post("/notes", status_code=201)
def post_notes(note: NoteCreate):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO notes (title, content)
                VALUES (%s, %s)
                RETURNING id, title, content;
                """,
                (note.title, note.content),
            )
            return cur.fetchone()


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, title, content FROM notes WHERE id = %s;",
                (note_id,),
            )
            note = cur.fetchone()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    return note
