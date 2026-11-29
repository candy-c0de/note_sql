import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

DB_NAME = "note_db"

# Making SQL
with sqlite3.connect(DB_NAME) as conn:
    cursor = conn.cursor()
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS note_table (
            id INTEGER PRIMARY KEY,
            title TEXT,
            note TEXT
        )
    """)

class Draft(BaseModel):
    id: int
    title : str
    note : str


# CREATE
@app.post("/create")
def create_note(data: Draft):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO note_table (id, title, note) Values (?,?,?)", 
                    (data.id, data.title, data.note)
        )
        conn.commit()
    return "Note was created"

# READ
@app.get("/read")
def read_note():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM note_table")
        reading = cursor.fetchall()
        conn.commit()
    return reading

# UPDATE
@app.post("/update/{id_url}")
def update_note(id_url: int, data: Draft):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE note_table SET title = ?, note = ? WHERE id = ?",
                    (data.title, data.note, id_url)
        )
        conn.commit()
    return(f"Row with id {id_url} got updated")

# DELETE
@app.delete("/delete/{id_del}")
def delete_note(id_del: int):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM note_table WHERE id = ?",
        (id_del,)
        )   
        conn.commit()
    return(f"Row with id {id_del} got deleted")





