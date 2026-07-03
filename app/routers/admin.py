from fastapi import APIRouter, Depends, Form, Request
from sqlmodel import Session

from app.core.csrf import obtener_csrf_token, verificar_csrf
from app.core.database import engine
from app.core.dependencies import admin_actual
from app.core.templates import templates
from app.models.usuario import Usuario
from app.services.usuarios import UsuarioYaExiste, crear_usuario

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/usuarios/nuevo")
def mostrar_form_usuario(request: Request, admin: Usuario = Depends(admin_actual)):
    """Muestra el formulario para crear una cuenta (solo admin)."""
    return templates.TemplateResponse(
        request,
        "admin_nuevo_usuario.html",
        {"csrf_token": obtener_csrf_token(request), "admin": admin},
    )


@router.post("/usuarios/nuevo")
def procesar_form_usuario(
    request: Request,
    admin: Usuario = Depends(admin_actual),
    usuario: str = Form(...),
    nombre: str = Form(...),
    contrasena: str = Form(...),
    confirmar: str = Form(...),
    es_admin: bool = Form(False),
    csrf_token: str = Form(""),
):
    """Valida los datos y crea la cuenta; muestra errores en la misma pagina."""
    verificar_csrf(request, csrf_token)

    usuario = usuario.strip().lower()
    nombre = nombre.strip()

    errores = []
    if len(usuario) < 3:
        errores.append("El usuario debe tener al menos 3 caracteres.")
    if " " in usuario:
        errores.append("El usuario no puede tener espacios.")
    if not nombre:
        errores.append("El nombre es obligatorio.")
    if len(contrasena) < 8:
        errores.append("La contrasena debe tener al menos 8 caracteres.")
    if contrasena != confirmar:
        errores.append("Las contrasenas no coinciden.")

    # Contexto que reutilizamos para volver a pintar el formulario
    contexto = {
        "csrf_token": obtener_csrf_token(request),
        "admin": admin,
        "usuario": usuario,
        "nombre": nombre,
    }

    if errores:
        contexto["error"] = " ".join(errores)
        return templates.TemplateResponse(request, "admin_nuevo_usuario.html", contexto)

    try:
        with Session(engine) as session:
            nuevo = crear_usuario(
                session,
                usuario=usuario,
                nombre=nombre,
                contrasena=contrasena,
                es_admin=es_admin,
            )
    except UsuarioYaExiste:
        contexto["error"] = f"El usuario '{usuario}' ya existe."
        return templates.TemplateResponse(request, "admin_nuevo_usuario.html", contexto)

    # Exito: formulario limpio + mensaje de confirmacion
    return templates.TemplateResponse(
        request,
        "admin_nuevo_usuario.html",
        {
            "csrf_token": obtener_csrf_token(request),
            "admin": admin,
            "ok": f"Cuenta '{nuevo.usuario}' creada correctamente.",
        },
    )
