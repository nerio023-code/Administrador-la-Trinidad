from getpass import getpass

from sqlmodel import Session, select

from app.core.database import engine
from app.core.passwords import hash_password
from app.models.usuario import Usuario


def resetear_password():
    print("=== Resetear contrasena ===")
    usuario = input("Usuario: ").strip()
    nueva = getpass("Nueva contrasena (no se vera): ")

    with Session(engine) as session:
        user = session.exec(
            select(Usuario).where(Usuario.usuario == usuario)
        ).first()
        if user is None:
            print(f"No existe el usuario '{usuario}'.")
            return
        user.password_hash = hash_password(nueva)
        session.add(user)
        session.commit()
        print(f"Contrasena de '{usuario}' actualizada.")


if __name__ == "__main__":
    resetear_password()
