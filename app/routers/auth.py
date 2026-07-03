from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse
from sqlmodel import Session, select

from app.core.csrf import obtener_csrf_token, verificar_csrf
from app.core.database import engine
from app.core.passwords import verify_password
from app.core.ratelimit import limiter
from app.core.templates import templates
from app.models.usuario import Usuario

router = APIRouter()


@router.get("/login")
def mostrar_login(request: Request):
    """Muestra el formulario de login."""
    return templates.TemplateResponse(
        request, "login.html", {"csrf_token": obtener_csrf_token(request)}
    )


@router.post("/login")
@limiter.limit("5/minute")
def procesar_login(
    request: Request,
    usuario: str = Form(...),
    contrasena: str = Form(...),
    csrf_token: str = Form(""),
):
    """Verifica las credenciales y crea la sesion."""
    verificar_csrf(request, csrf_token)

    with Session(engine) as session:
        user = session.exec(
            select(Usuario).where(Usuario.usuario == usuario)
        ).first()

    if user is None or not verify_password(contrasena, user.password_hash):
        return templates.TemplateResponse(
            request,
            "login.html",
            {
                "error": "Usuario o contrasena incorrectos",
                "csrf_token": obtener_csrf_token(request),
            },
            status_code=401,
        )

    request.session["usuario_id"] = user.id
    return RedirectResponse(url="/", status_code=303)


@router.post("/logout")
def logout(request: Request, csrf_token: str = Form("")):
    """Cierra la sesion (borra los datos de sesion) y vuelve al login."""
    verificar_csrf(request, csrf_token)
    request.session.clear()
    return RedirectResponse(url="/login", status_code=303)
