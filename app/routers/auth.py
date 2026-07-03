from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse
from sqlmodel import Session, select

from app.core.database import engine
from app.core.passwords import verify_password
from app.core.templates import templates
from app.models.usuario import Usuario

router = APIRouter()


@router.get("/login")
def mostrar_login(request: Request):
    """Muestra el formulario de login."""
    return templates.TemplateResponse(request, "login.html")


@router.post("/login")
def procesar_login(
    request: Request,
    usuario: str = Form(...),
    contrasena: str = Form(...),
):
    """Verifica las credenciales y crea la sesion."""
    with Session(engine) as session:
        user = session.exec(
            select(Usuario).where(Usuario.usuario == usuario)
        ).first()

    if user is None or not verify_password(contrasena, user.password_hash):
        return templates.TemplateResponse(
            request,
            "login.html",
            {"error": "Usuario o contrasena incorrectos"},
            status_code=401,
        )

    request.session["usuario_id"] = user.id
    return RedirectResponse(url="/", status_code=303)
