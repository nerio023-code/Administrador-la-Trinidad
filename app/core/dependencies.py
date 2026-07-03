from fastapi import HTTPException, Request, status
from sqlmodel import Session

from app.core.database import engine
from app.models.usuario import Usuario


def usuario_actual(request: Request) -> Usuario:
    """Devuelve el usuario logueado. Si no hay sesion, redirige al login."""
    usuario_id = request.session.get("usuario_id")
    if usuario_id is None:
        # No hay sesion: mandamos al login
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            headers={"Location": "/login"},
        )

    with Session(engine) as session:
        user = session.get(Usuario, usuario_id)

    if user is None:
        # La sesion apunta a un usuario que ya no existe: limpiar y al login
        request.session.clear()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            headers={"Location": "/login"},
        )

    return user


def admin_actual(request: Request) -> Usuario:
    """Como usuario_actual, pero ademas exige que el usuario sea administrador."""
    usuario = usuario_actual(request)
    if not usuario.es_admin:
        # Esta logueado, pero no tiene permiso: 403 Prohibido
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permiso para esta accion",
        )
    return usuario