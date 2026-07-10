from sqlmodel import Session, create_engine

from app.core.config import settings

# URL ya normalizada (SQLite en local, Postgres en produccion).
database_url = settings.sqlalchemy_url

# SQLite necesita este ajuste para usarse desde un servidor web.
connect_args = (
    {"check_same_thread": False}
    if database_url.startswith("sqlite")
    else {}
)

# El engine es la conexion a la base de datos (se crea una vez).
engine = create_engine(
    database_url,
    echo=settings.debug,  # en modo debug imprime el SQL que ejecuta (util para aprender)
    connect_args=connect_args,
)


def get_session():
    """Dependencia de FastAPI: entrega una sesion de BD y la cierra al terminar."""
    with Session(engine) as session:
        yield session
