import requests
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from . import ai, models, schemas
from .database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Local AI-Powered CRUD API")


def find_note(note_id: int, db: Session) -> models.Note:
    note = db.get(models.Note, note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notes", status_code=201)
def create_note(data: schemas.NoteIn, db: Session = Depends(get_db)):
    note = models.Note(title=data.title, content=data.content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


@app.get("/notes")
def list_notes(db: Session = Depends(get_db)):
    return db.query(models.Note).all()


@app.get("/notes/{note_id}")
def get_note(note_id: int, db: Session = Depends(get_db)):
    return find_note(note_id, db)


@app.put("/notes/{note_id}")
def update_note(note_id: int, data: schemas.NoteIn, db: Session = Depends(get_db)):
    note = find_note(note_id, db)
    note.title = data.title
    note.content = data.content
    db.commit()
    db.refresh(note)
    return note


@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = find_note(note_id, db)
    db.delete(note)
    db.commit()
    return {"message": "Note deleted"}


@app.post("/ai/ask")
def ask(data: schemas.Question, db: Session = Depends(get_db)):
    try:
        answer = ai.ask_model(data.question)
    except requests.RequestException:
        raise HTTPException(
            status_code=503,
            detail="AI model is not available. Check that Ollama is running.",
        )
    row = models.QAHistory(question=data.question, answer=answer)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@app.get("/ai/history")
def history(db: Session = Depends(get_db)):
    return db.query(models.QAHistory).all()
