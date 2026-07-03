from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from app.core.config import settings
from app.core.security import register_security_headers

app = FastAPI(title=settings.app_name, debug=settings.debug)

# Sesiones de usuario: guarda datos (ej. quien inicio sesion) en una cookie
# FIRMADA con la SECRET_KEY. Si alguien altera la cookie, la firma no cuadra y se rechaza.
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.secret_key,
    https_only=not settings.debug,  # la cookie solo viaja por HTTPS en produccion
    same_site="lax",                # no se envia desde otros sitios (ayuda anti-CSRF)
)

# Cabeceras de seguridad en toda la app
register_security_headers(app)


@app.get("/health")
def health():
    """Ruta de salud: confirma que la app esta viva y respondiendo."""
    return {"status": "ok"}
