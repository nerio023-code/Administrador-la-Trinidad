from getpass import getpass

from sqlmodel import Session, select

from app.core.database import engine
from app.core.passwords import hash_password
from app.models.usuario import Usuario


def crear_admin():
    print("=== Crear usuario administrador ===")
    usuario = input("Usuario: ").strip()
    nombre = input("Nombre: ").strip()
    password = getpass("Contrasena (no se vera al escribir): ")

    with Session(engine) as session:
        # ¿Ya existe un usuario con ese nombre?
        existente = session.exec(
            select(Usuario).where(Usuario.usuario == usuario)
        ).first()
        if existente is not None:
            print(f"Ya existe un usuario '{usuario}'. Cancelado.")
            return

        admin = Usuario(
            usuario=usuario,
            nombre=nombre,
            password_hash=hash_password(password),
            es_admin=True,
        )
        session.add(admin)
        session.commit()
        session.refresh(admin)
        print(f"Admin '{usuario}' creado con exito (id={admin.id}).")


if __name__ == "__main__":
    crear_admin()
