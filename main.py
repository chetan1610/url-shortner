from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

app = FastAPI()

links = {}      # the notebook: token -> long URL
counter = 0     # the last token we gave out


@app.post("/shorten")
def shorten(url: str):
    global counter
    counter = counter + 1
    code = str(counter)
    links[code] = url
    return {"short_url": f"http://localhost:8000/{code}"}


@app.get("/{code}")
def open_link(code: str):
    if code not in links:
        raise HTTPException(status_code=404, detail="Link not found")
    return RedirectResponse(links[code], status_code=302)