from sqlmodel import Session, select

from app.core.passwords import hash_password
from app.models.usuario import Usuario


class UsuarioYaExiste(Exception):
    """Se intento crear un usuario con un nombre de usuario ya tomado."""


def crear_usuario(
    session: Session,
    *,
    usuario: str,
    nombre: str,
    contrasena: str,
    es_admin: bool = False,
) -> Usuario:
    """Crea un usuario nuevo. Lanza UsuarioYaExiste si el nombre ya esta tomado."""
    ya_existe = session.exec(
        select(Usuario).where(Usuario.usuario == usuario)
    ).first()
    if ya_existe is not None:
        raise UsuarioYaExiste(usuario)

    nuevo = Usuario(
        usuario=usuario,
        nombre=nombre,
        password_hash=hash_password(contrasena),
        es_admin=es_admin,
    )
    session.add(nuevo)
    session.commit()
    session.refresh(nuevo)
    return nuevo
