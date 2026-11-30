from fastapi import HTTPException
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API", version="0.1.0")


@app.get('/health')
def health():
    return {"status": "ok"}

@app.get('/hello')
def hello():
    return {"message": "Hello from Notes API"}


class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=80)
    content: str = Field(..., min_length=1, max_length=500)


notes: list[dict] = []
next_id: int = 1


@app.get("/notes")
def get_notes():
    return notes


@app.post("/notes", status_code=201)
def post_notes(note: NoteCreate):
    global next_id

    new_note = {
        "id": next_id,
        **note.model_dump(),
    }

    notes.append(new_note)
    next_id += 1

    return new_note


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            return note

    raise HTTPException(status_code=404, detail="Note not found")