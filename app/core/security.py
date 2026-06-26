from app.core.config import settings


def register_security_headers(app):
    """Anade cabeceras de seguridad a TODAS las respuestas de la app."""

    @app.middleware("http")
    async def add_security_headers(request, call_next):
        response = await call_next(request)

        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"

        # CSP basica: solo recursos del propio sitio.
        # Se excluye /docs porque Swagger carga desde un CDN externo.
        if not request.url.path.startswith(("/docs", "/redoc", "/openapi.json")):
            response.headers["Content-Security-Policy"] = "default-src 'self'"

        # HSTS solo en produccion (solo tiene efecto sobre HTTPS).
        if not settings.debug:
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

        return response
