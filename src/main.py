from fastapi import HTTPException
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
import os
import psycopg
from psycopg.rows import dict_row

app = FastAPI(title="Notes API", version="0.1.0")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/notes_db",
)

def get_conn():
    return psycopg.connect(DATABASE_URL)


@app.get('/health')
def health():
    return {"status": "ok"}

@app.get('/hello')
def hello():
    return {"message": "Hello from Notes API"}


class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=80)
    content: str = Field(..., min_length=1, max_length=500)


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