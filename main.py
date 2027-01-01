import sqlite3

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

app = FastAPI()


def get_db():
    return sqlite3.connect("links.db")


# Runs when the server starts: make the table if it isn't there
db = get_db()
db.execute("CREATE TABLE IF NOT EXISTS links (id INTEGER PRIMARY KEY, url TEXT NOT NULL)")
db.commit()
db.close()


@app.post("/shorten")
def shorten(url: str):
    db = get_db()
    cursor = db.execute("INSERT INTO links (url) VALUES (?)", (url,))
    db.commit()
    code = cursor.lastrowid
    db.close()
    return {"short_url": f"http://localhost:8000/{code}"}


@app.get("/{code}")
def open_link(code: str):
    db = get_db()
    row = db.execute("SELECT url FROM links WHERE id = ?", (code,)).fetchone()
    db.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Link not found")
    return RedirectResponse(row[0], status_code=302)