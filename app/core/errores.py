"""Manejadores de errores: convierten un 404/403/500 en una página con la
marca, en vez del JSON crudo de FastAPI. Se activan desde main.py.

Un 'exception handler' es una función que FastAPI llama cuando ocurre cierto
tipo de error, para decidir qué responder.
"""
from fastapi import Request
from fastapi.responses import RedirectResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.config import settings
from app.core.templates import templates

# Título + mensaje amable por código. Lo que no esté aquí usa el genérico.
MENSAJES = {
    403: ("Acceso denegado", "No tienes permiso para entrar a este corral."),
    404: ("Página no encontrada", "Esta res se escapó del corral. La página que buscas no existe."),
    500: ("Algo salió mal", "Tuvimos un problema en el establo. Intenta de nuevo en un momento."),
}
GENERICO = ("Algo salió mal", "Ocurrió un error inesperado.")


def _pagina_error(request: Request, codigo: int):
    """Renderiza error.html con el mensaje que corresponde al código."""
    titulo, mensaje = MENSAJES.get(codigo, GENERICO)
    return templates.TemplateResponse(
        request,
        "error.html",
        {"codigo": codigo, "titulo": titulo, "mensaje": mensaje},
        status_code=codigo,
    )


async def manejar_http_exception(request: Request, exc: StarletteHTTPException):
    """Atrapa los HTTPException (404, 403, etc.)."""
    # Los 3xx NO son errores: son redirecciones (ej. mandar al login sin sesión).
    # Hay que respetar su destino (Location), no mostrar una página de error.
    if exc.status_code < 400:
        destino = (exc.headers or {}).get("Location")
        if destino:
            return RedirectResponse(destino, status_code=exc.status_code)
    return _pagina_error(request, exc.status_code)


async def manejar_error_interno(request: Request, exc: Exception):
    """Atrapa cualquier error no previsto (500). NUNCA mostramos el detalle
    técnico al usuario: sería una fuga de información (riesgo de seguridad)."""
    return _pagina_error(request, 500)


def registrar_errores(app):
    """Activa las páginas de error propias en la app."""
    app.add_exception_handler(StarletteHTTPException, manejar_http_exception)
    # El 500 amable solo en producción; en desarrollo dejamos ver el traceback
    # completo para poder depurar.
    if not settings.debug:
        app.add_exception_handler(Exception, manejar_error_interno)
