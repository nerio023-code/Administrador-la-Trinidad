from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Usuario(SQLModel, table=True):
    # Clave primaria: numero unico automatico
    id: int | None = Field(default=None, primary_key=True)

    # Nombre de usuario para entrar (unico; indexado porque buscamos por el al hacer login)
    usuario: str = Field(unique=True, index=True, max_length=50)

    # Aqui va el HASH de la contrasena (Argon2), nunca la contrasena real
    password_hash: str = Field(max_length=255)

    # Nombre para mostrar
    nombre: str = Field(max_length=100)

    # Si es admin, puede crear cuentas. Por defecto NO.
    es_admin: bool = Field(default=False)

    # Campo de auditoria: cuando se creo la cuenta
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
