from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Lee las variables desde el archivo .env
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Administrador La Trinidad"
    debug: bool = False
    secret_key: str
    database_url: str = "sqlite:///./trinidad.db"

    @property
    def sqlalchemy_url(self) -> str:
        """URL lista para SQLAlchemy. Render entrega 'postgres://...', pero
        SQLAlchemy 2.0 exige 'postgresql+psycopg://...' (psycopg v3).
        Normalizamos aqui, en un solo lugar (lo usan el motor y Alembic)."""
        url = self.database_url
        if url.startswith("postgres://"):
            return "postgresql+psycopg://" + url[len("postgres://"):]
        if url.startswith("postgresql://"):
            return "postgresql+psycopg://" + url[len("postgresql://"):]
        return url


# Instancia unica que importaremos en toda la app
settings = Settings()
