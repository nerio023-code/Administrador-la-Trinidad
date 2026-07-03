from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from app.core.config import settings
from app.core.security import register_security_headers
from app.routers import auth, paginas

app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    SessionMiddleware,
    secret_key=settings.secret_key,
    https_only=not settings.debug,
    same_site="lax",
)

register_security_headers(app)

# Rutas
app.include_router(auth.router)
app.include_router(paginas.router)


@app.get("/health")
def health():
    """Ruta de salud: confirma que la app esta viva y respondiendo."""
    return {"status": "ok"}
