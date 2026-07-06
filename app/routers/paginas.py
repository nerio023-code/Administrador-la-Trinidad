from fastapi import APIRouter, Depends, Request

from app.core.csrf import obtener_csrf_token
from app.core.dependencies import usuario_actual
from app.core.templates import templates
from app.models.usuario import Usuario
from sqlmodel import Session
from app.core.database import engine
from app.services.reses import censo_hato


router = APIRouter()


@router.get("/")
def inicio(request: Request, usuario: Usuario = Depends(usuario_actual)):
    """Pagina de inicio: censo del hato del usuario."""
    with Session(engine) as session:
        censo = censo_hato(session, usuario.id)
    return templates.TemplateResponse(
        request,
        "inicio.html",
        {
            "usuario": usuario,
            "csrf_token": obtener_csrf_token(request),
            "censo": censo,
        },
    )

