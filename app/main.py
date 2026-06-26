from fastapi import FastAPI

from app.core.config import settings
from app.core.security import register_security_headers

app = FastAPI(title=settings.app_name, debug=settings.debug)

# Activa las cabeceras de seguridad en toda la app
register_security_headers(app)


@app.get("/health")
def health():
    """Ruta de salud: confirma que la app esta viva y respondiendo."""
    return {"status": "ok"}
