from fastapi import FastAPI

from app.core.config import settings

# El title y el modo debug ahora vienen de la configuracion (.env)
app = FastAPI(title=settings.app_name, debug=settings.debug)


@app.get("/health")
def health():
    """Ruta de salud: confirma que la app esta viva y respondiendo."""
    return {"status": "ok"}
