from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Lee las variables desde el archivo .env
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Administrador La Trinidad"
    debug: bool = False
    secret_key: str
    database_url: str = "sqlite:///./trinidad.db"


# Instancia unica que importaremos en toda la app
settings = Settings()
