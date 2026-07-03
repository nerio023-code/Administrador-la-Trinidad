from fastapi import APIRouter, Depends, Request

from app.core.csrf import obtener_csrf_token
from app.core.dependencies import usuario_actual
from app.core.templates import templates
from app.models.usuario import Usuario

router = APIRouter()


@router.get("/")
def inicio(request: Request, usuario: Usuario = Depends(usuario_actual)):
    """Pagina de inicio: solo visible con sesion activa."""
    return templates.TemplateResponse(
        request,
        "inicio.html",
        {"usuario": usuario, "csrf_token": obtener_csrf_token(request)},
    )
