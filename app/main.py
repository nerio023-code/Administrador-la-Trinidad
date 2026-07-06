from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from starlette.middleware.sessions import SessionMiddleware

from app.core.config import settings
from app.core.errores import registrar_errores
from app.core.ratelimit import limiter
from app.core.security import register_security_headers
from app.routers import admin, auth, paginas, reses


app = FastAPI(title=settings.app_name, debug=settings.debug)

# Sirve archivos estaticos (CSS, imagenes) desde /static
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Rate limiting: registra el limitador y el manejador del error 429
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    SessionMiddleware,
    secret_key=settings.secret_key,
    https_only=not settings.debug,
    same_site="lax",
)

register_security_headers(app)
registrar_errores(app)

app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(reses.router)
app.include_router(paginas.router)


@app.get("/health")
def health():
    """Ruta de salud: confirma que la app esta viva y respondiendo."""
    return {"status": "ok"}
