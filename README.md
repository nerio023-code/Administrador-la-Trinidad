# Administrador La Trinidad

Aplicacion web para gestionar el inventario de ganado de la finca La Trinidad
(reses, vacunacion, ventas), pensada para usarse desde el telefono. Multi-tenant:
cada usuario gestiona su propio hato de forma aislada.

Proyecto de aprendizaje: backend en FastAPI con foco en seguridad web.

## Stack
- **Backend:** FastAPI + SQLModel
- **Base de datos:** SQLite (desarrollo) -> PostgreSQL (produccion)
- **Migraciones:** Alembic
- **Plantillas:** Jinja2
- **Entorno y paquetes:** uv (Python 3.13)
- **Tests:** pytest

## Puesta en marcha (local)

Requisito: tener instalado [uv](https://docs.astral.sh/uv/).

```bash
# 1. Instalar dependencias (crea el entorno y descarga Python 3.13)
uv sync

# 2. Crear el archivo .env a partir de la plantilla
cp .env.example .env

# 3. Generar una SECRET_KEY y ponerla en el .env
uv run python -c "import secrets; print(secrets.token_hex(32))"
#    -> copia el resultado en la linea SECRET_KEY del .env

# 4. Crear la base de datos aplicando las migraciones
uv run alembic upgrade head

# 5. Arrancar el servidor de desarrollo
uv run uvicorn app.main:app --reload
```

La app queda en http://127.0.0.1:8000 (documentacion interactiva en `/docs`).

> Si el puerto 8000 esta ocupado por otra app, usa `--port 8001`.

## Tests

```bash
uv run pytest -v
```

## Estructura

```
app/
  core/        # configuracion, seguridad, base de datos
  routers/     # endpoints (rutas)
  services/    # logica de negocio
  models/      # modelos de datos (tablas)
  templates/   # HTML (Jinja2)
  static/      # CSS, imagenes
  main.py      # punto de entrada de la app
migrations/    # migraciones de Alembic
tests/         # pruebas automaticas
docs/TEORIA.md # cuaderno de teoria del proyecto
```

## Planificacion

Toda la planificacion (vision, requisitos, roadmap) vive en `.planning/`.
