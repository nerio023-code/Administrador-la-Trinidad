import os

# ⬇️ IMPORTANTE: esto va ANTES de importar la app.
# Le decimos a la app que use una base de datos de PRUEBA, no la real.
os.environ["DATABASE_URL"] = "sqlite:///./test.db"
os.environ["DEBUG"] = "true"

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel

import app.models  # noqa: F401  — registra los modelos en SQLModel.metadata
from app.core.database import engine
from app.core.ratelimit import limiter
from app.main import app
from app.services.usuarios import crear_usuario

# En los tests apagamos el rate limiting: hacemos varios logins seguidos y
# no queremos que el limite (5/min) los cuente y provoque fallos falsos.
# Ya verificamos a mano que el rate limiting funciona (429 tras 5 intentos).
limiter.enabled = False


@pytest.fixture(autouse=True)
def base_de_datos_limpia():
    """Antes de cada test crea las tablas vacias; al terminar las borra."""
    SQLModel.metadata.create_all(engine)
    yield
    SQLModel.metadata.drop_all(engine)


@pytest.fixture
def client():
    """Un cliente HTTP de mentira que llama a la app sin levantar servidor."""
    return TestClient(app)


@pytest.fixture
def admin():
    """Crea un usuario administrador de prueba. Devuelve usuario y clave."""
    with Session(engine) as session:
        usuario = crear_usuario(
            session,
            usuario="admin_test",
            nombre="Admin Test",
            contrasena="clave1234",
            es_admin=True,
        )
        return {"usuario": usuario.usuario, "contrasena": "clave1234"}


@pytest.fixture
def usuario():
    """Crea un usuario NORMAL (no admin) de prueba. Devuelve usuario y clave."""
    with Session(engine) as session:
        u = crear_usuario(
            session,
            usuario="normal_test",
            nombre="Usuario Normal",
            contrasena="clave1234",
            es_admin=False,
        )
        return {"usuario": u.usuario, "contrasena": "clave1234"}
