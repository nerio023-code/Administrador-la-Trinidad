from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    """Ruta de salud: confirma que la app esta viva y respondiendo."""
    return {"status": "ok"} 