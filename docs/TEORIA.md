# 📚 Teoría — Administrador La Trinidad

Cuaderno de conceptos que vamos aprendiendo al construir el proyecto.
Cada vez que se explica algo nuevo, se añade aquí. Base para un documento de estudio futuro.

---

## Índice
1. [Herramientas y entorno](#1-herramientas-y-entorno)
2. [La terminal](#2-la-terminal)
3. [Git — control de versiones](#3-git--control-de-versiones)
4. [Ingeniería de requisitos](#4-ingeniería-de-requisitos)
5. [Arquitectura y flexibilidad](#5-arquitectura-y-flexibilidad)
6. [Seguridad](#6-seguridad)
7. [Modelado de datos](#7-modelado-de-datos)
8. [Frontend y diseño](#8-frontend-y-diseño)
9. [Python más allá de lo básico](#9-python-más-allá-de-lo-básico)
10. [Relaciones, evolución del esquema y datos calculados](#10-relaciones-evolución-del-esquema-y-datos-calculados)

---

## 1. Herramientas y entorno

### uv
Gestor de proyectos Python *todo-en-uno* (escrito en Rust, muy rápido). Reemplaza a varias herramientas:
- `pip` → instalar paquetes
- `venv`/`virtualenv` → entornos aislados
- `pyenv` → manejar versiones de Python

Comandos clave:
- `uv init --python 3.13` → inicializa el proyecto fijando la versión de Python.
- `uv add <paquete>` → instala una librería, la anota en `pyproject.toml` y actualiza `uv.lock`.
- `uv run <comando>` → ejecuta algo dentro del entorno del proyecto.

### Entorno virtual (`.venv/`)
Carpeta aislada donde viven SOLO las librerías de este proyecto. Evita que choquen con otros proyectos o con el Python del sistema. `uv` la crea y maneja sola. **No se sube a git** (se regenera desde `uv.lock`).

### `pyproject.toml`
El "carné de identidad" del proyecto (estándar moderno). Declara: nombre, versión, qué Python necesita (`requires-python`) y la lista de **dependencias**. Reemplaza al viejo `requirements.txt` + `setup.py`.

### `.python-version`
Archivito que contiene la versión fijada (ej. `3.13`). Es la "tachuela": quien clone el repo usa exactamente ese Python.

### `uv.lock` (candado de versiones)
Anota las versiones EXACTAS de TODAS las dependencias (y las dependencias de las dependencias). Garantiza que en tu Mac, en Render y en otra máquina se instale *exactamente lo mismo*. **Sí se sube a git.**

### Por qué Python 3.13 y no 3.14
La 3.14 es demasiado nueva: algunas librerías aún no la soportan. La 3.13 es estable y madura → el punto dulce. Cambiar de versión con uv es un solo comando.

---

## 2. La terminal

### Cómo interpreta los comandos
Lo primero que escribes y luego Enter, la terminal lo trata como un **programa a ejecutar**. Por eso escribir el nombre de una carpeta (ej. `.venv/`) da `permission denied`: una carpeta no es un programa ejecutable.

### Buffer del editor vs archivo en disco
Cuando escribes en un editor (VS Code), el texto vive primero en la **memoria del editor** (*buffer*). Solo al guardar (`Cmd+S`) se **escribe al disco**. Programas como `cat`, `python` o `uvicorn` leen el **disco**, no tu buffer. Por eso: si no guardas, ven el archivo viejo/vacío. Pista en VS Code: un **punto ●** en la pestaña = cambios sin guardar.

### curl — probar endpoints desde la terminal
- `curl -I <url>` → petición **HEAD**, muestra solo cabeceras. (Si el endpoint solo acepta GET, da `405 Method Not Allowed`.)
- `curl -i <url>` → petición **GET**, muestra cabeceras + cuerpo.

### Heredoc — crear archivos desde la terminal
```bash
cat > archivo.txt << 'EOF'
contenido
del archivo
EOF
```
`cat > archivo << 'EOF'` escribe todo lo que pongas entre los marcadores `EOF` dentro del archivo. Las comillas en `'EOF'` evitan que la terminal interprete símbolos como `$` (los deja literales).

---

## 3. Git — control de versiones

### ¿Qué es?
Sistema que guarda la **historia completa** del proyecto y te deja viajar por ella. Resuelve el caos de carpetas tipo `proyecto_final_v2_AHORA_SI`. Permite: volver atrás, ver qué cambió, experimentar sin miedo y trabajar en equipo.

### Conceptos clave
- **Repositorio (repo):** el proyecto bajo el cuidado de git. La historia vive en la carpeta oculta `.git/` (no tocar).
- **Commit:** una "foto" guardada del proyecto en un momento, con un mensaje. La cadena de commits es la historia.
- **Hash:** el identificador único de cada commit (ej. `c36ceea`).

### Los dos pasos de un commit
1. `git add <archivos>` (o `git add .`) → **preparar** (staging): elegir qué entra en la foto.
2. `git commit -m "mensaje"` → **guardar** la foto en la historia.

Son dos pasos para que TÚ decidas qué entra en cada commit.

### Conventional Commits (convención de mensajes)
Cada mensaje empieza con un tipo:
- `feat:` nueva funcionalidad
- `fix:` arreglo de bug
- `chore:` mantenimiento/configuración
- `docs:` documentación
- `refactor:`, `test:`, `security:`, ...

### Ver la historia
```bash
git log --oneline
git status        # qué archivos son nuevos/modificados, qué ignora git
```

### Volver a versiones anteriores (4 formas)
| Quiero... | Comando | ¿Seguro? |
|-----------|---------|----------|
| Ver una versión vieja (mirar) | `git checkout <hash>` → volver con `git switch -` | ✅ |
| Deshacer ediciones NO guardadas | `git restore <archivo>` (o `git restore .`) | ✅ |
| Deshacer un commit YA hecho | `git revert <hash>` (crea un commit que lo cancela; no borra historia) | ✅ recomendado |
| Borrar commits recientes | `git reset --hard <hash>` | ⚠️ destructivo |

**Regla de oro:** para deshacer algo guardado usa `git revert`. Antes de cualquier maniobra, `git log --oneline` para saber dónde estás.

### GitHub
Página web donde *subes* (respaldas) tu repositorio en la nube. Git vive en tu Mac; GitHub es la copia online. Render lee tu repo de GitHub para desplegar la app.

---

## 4. Ingeniería de requisitos

### Requisito atómico
Una sola capacidad por requisito. Pista de que hay que partir: una "**y**" que une dos acciones distintas (ej. "sesión persistente **y** cerrar sesión" → dos requisitos). Se separa cuando cada parte puede construirse/fallar por separado; se mantiene junto cuando es una sola acción aunque tenga varios campos (ej. "registrar res con nombre, sexo, fecha..." es UN requisito).

Un buen requisito es: **específico y testeable** ("el papá inicia sesión con usuario y contraseña"), **centrado en el usuario** ("el papá puede X", no "el sistema hace Y") y **atómico**.

### v1 / v2 / Out of Scope
- **v1:** lo que SÍ se construye ahora.
- **v2 / Diferido:** importa, pero se hace después (deja por escrito que no se olvidó).
- **Out of Scope:** se descarta con razón (la intención: "esto no es para este proyecto").

### Trazabilidad
Tabla que mapea cada requisito (por su ID, ej. `INV-03`) a su fase. Sirve de checklist: si un requisito queda sin fase, algo se escapó.

---

## 5. Arquitectura y flexibilidad

### "Escala para el problema que tienes, no el que fantaseas"
Un manual es una guía, no un dogma. Se aplica lo que aporta y se descarta la sobre-ingeniería (ej. RBAC, MFA, Redis, WAF para ≤10 usuarios conocidos).

### Arquitectura en capas
`routers/` (reciben requests) → `services/` (lógica de negocio) → `models/` (datos). Añadir una feature nueva mañana es un módulo nuevo, no reescribir lo viejo. Esto da **flexibilidad**.

### Migraciones (Alembic)
La base de datos *evoluciona* sin perder datos: agregar una columna = una migración, no recrear la tabla.

### Config por entorno
Pasar de SQLite (desarrollo) a PostgreSQL (producción) es cambiar una variable, no el código.

---

## 6. Seguridad
> Principio base: la seguridad no es una feature que se agrega al final, es la base que se diseña desde el día 0.

### Secretos fuera del código (`.env` + `.gitignore`)
Las claves (Cloudflare, clave de sesiones) van en un archivo `.env` que **NUNCA** se sube a git (va en `.gitignore`). Subir secretos a git es la fuga #1 de los principiantes.

### Configuración fuera del código (regla 12-factor)
La configuración (lo que cambia según el entorno o es secreto) va **fuera del código**, en variables de entorno. Beneficios: seguridad (secretos no en git) y flexibilidad (misma app, distinta config en dev vs prod). Tres piezas:
- **`.env`** → valores reales, incluidos secretos. NO va a git (vive solo en tu máquina).
- **`.env.example`** → plantilla con los nombres de las variables, SIN valores reales. SÍ va a git (documenta qué se necesita).
- **`pydantic-settings`** → librería que lee y **valida** el `.env` (clase `BaseSettings`).

Generar una clave secreta segura:
```bash
uv run python -c "import secrets; print(secrets.token_hex(32))"
```
`secrets` genera aleatoriedad criptográficamente segura (no uses `random` para esto).

### Gestión de la SECRET_KEY
La `SECRET_KEY` firma las cookies de sesión y los tokens CSRF; si se filtra, alguien podría falsificar sesiones. Reglas:
- Vive en el `.env` (local). NUNCA en git, chats, capturas ni compartida.
- **Dev y producción usan claves DISTINTAS.**
- En producción (Render) NO se sube el `.env`: la clave se pone como **variable de entorno** en el panel del servicio.
- La de dev es regenerable (perderla solo cierra sesiones). La de prod conviene respaldarla en un **gestor de contraseñas**.

### `.gitignore`
Lista de archivos/carpetas que git debe ignorar. En este proyecto: `.venv/` (pesado, recreable), `.env` (secretos), `*.db` (datos locales), `__pycache__/` (basura), `.DS_Store` (mac).

### OWASP — riesgos comunes y su defensa
- **SQL Injection:** usar siempre ORM (SQLModel), nunca concatenar SQL con input del usuario.
- **XSS (Cross-Site Scripting):** escapar las salidas en las plantillas. Jinja2 lo hace por defecto (auto-escape) — no desactivarlo.
- **CSRF:** token CSRF en todo formulario POST (FastAPI no lo trae; se hace manual).
- **IDOR:** verificar en el backend que el recurso pedido es del usuario logueado (ver multi-tenancy).
- **Misconfiguration:** `DEBUG=False` en producción; no mostrar errores detallados al usuario.

### Otras medidas del baseline
- **Argon2** para hashear contraseñas (nunca en texto plano).
- **Cookies seguras:** HttpOnly + Secure + SameSite, con expiración.
- **Rate limiting** en el login (anti fuerza bruta).
- **Validación estricta** de inputs (Pydantic: tipos, longitudes).
- **Cabeceras de seguridad:** CSP, HSTS, X-Frame-Options, X-Content-Type-Options, CORS.
- **HTTPS + HSTS** en producción.
- **`uv pip audit`** para detectar dependencias vulnerables.

### Middleware y cabeceras de seguridad
Un **middleware** es un filtro que se ejecuta en **cada** petición/respuesta — ideal para aplicar algo a toda la app (seguridad, logs). En FastAPI: `@app.middleware("http")`.

Las **cabeceras de seguridad** son instrucciones HTTP para el navegador:
- `X-Content-Type-Options: nosniff` → no adivinar tipos de archivo (anti MIME-sniffing).
- `X-Frame-Options: DENY` → no permitir incrustar la web en un iframe (anti clickjacking).
- `Referrer-Policy: no-referrer` → no filtrar a dónde navega el usuario.
- `Content-Security-Policy` → qué recursos puede cargar la página (defensa fuerte anti XSS).
- `Strict-Transport-Security` (HSTS) → obliga HTTPS (solo aplica en producción/HTTPS).

Cuidado: una CSP estricta (`default-src 'self'`) puede romper herramientas que usan CDN (ej. `/docs` de Swagger) → se excluyen esas rutas.

### Sesiones vs JWT
- **Sesiones server-side:** el servidor recuerda quién eres (cookie de sesión). Más simple y seguro para apps que renderizan HTML. → Lo que usamos en v1.
- **JWT:** un token que el cliente guarda. Útil para APIs/SPAs. Se reconsidera cuando se haga la API para la app Android.

### Multi-tenancy (varios usuarios aislados)
Una sola app, varios usuarios, **cada uno ve solo sus datos**. Se logra con un campo `usuario_id` (dueño) en cada registro y filtrando toda consulta por el usuario logueado. Aquí la **protección IDOR** pasa de teórica a crítica: sin ella, el usuario A vería las reses del usuario B cambiando un número en la URL.

### Seguridad en subida de archivos (la foto)
Subir archivos es un punto peligroso. Defensas: validar el tipo real (no solo la extensión), limitar el tamaño, **re-codificar la imagen** para limpiar contenido malicioso, no confiar en el nombre del archivo, generar una clave/nombre seguro.

### Mapa de seguridad del proyecto (por fase)
- **Fase 1 (hecho):** cabeceras de seguridad, `.env` fuera de git, DEBUG por entorno.
- **Fase 2 (auth):** Argon2, cookies seguras, CSRF, rate limiting, guard de sesión, mensajes genéricos en login (anti enumeración de usuarios), expiración de sesión.
- **Fases 3+ (datos):** validación Pydantic, ORM (anti SQLi), auto-escape Jinja2 (anti XSS), IDOR/aislamiento por dueño, menor privilegio.
- **Fase 4 (fotos):** validación de subidas (tipo real, tamaño, re-codificar, nombre seguro), límite de tamaño del request, claves R2 por usuario.
- **Fase 8 (prod):** HTTPS+HSTS, DEBUG=False, secretos como env vars, `uv pip audit`, páginas de error propias, quizá desactivar `/docs`, Sentry, backups.
- **Transversal:** nunca loguear secretos, commits sin secretos, tests de seguridad.
- **Fuera a propósito (≤10 usuarios):** RBAC, MFA, WAF, Redis, staging.

### Cloudflare R2 / S3
R2 es almacenamiento de objetos (archivos) **compatible con S3** (el estándar de la industria). Se usa con la librería `boto3`. Se eligió porque el disco de Render es **efímero** (se borra al redesplegar) y R2 persiste las fotos. Aprender S3 es una skill transferible.

---

## 9. Base de datos y migraciones (SQLModel + Alembic)

### Engine y Session
- **Engine** → la conexión a la base de datos (se crea una vez, vive toda la app): `create_engine(url)`.
- **Session** → una "conversación" con la BD para una operación/petición. Se abre, se usa, se cierra. En FastAPI se entrega con una dependencia (`get_session`) que la cierra sola.

### Insertar y consultar con Session
- **Insertar:** crear el objeto → `session.add(obj)` → `session.commit()` (lo escribe) → `session.refresh(obj)` (trae el id que asignó la BD).
- **Consultar:** `session.exec(select(Modelo).where(condicion)).first()` (el primero o `None`) o `.all()` (lista).

### SQLite y `check_same_thread`
SQLite es una BD en un solo archivo (cero configuración), ideal para desarrollo. Necesita `connect_args={"check_same_thread": False}` para usarse desde un servidor web (varios hilos).

### Alembic — migraciones
Una **migración** es un archivo que describe un cambio en el esquema (crear tabla, agregar columna). Versiona la BD como git versiona el código.
- `alembic init migrations` → crea la configuración.
- `alembic revision --autogenerate -m "msg"` → compara tus modelos con la BD y **genera** una migración con las diferencias.
- `alembic upgrade head` → **aplica** las migraciones pendientes.
- `alembic downgrade -1` → revierte la última.
- `alembic current` / `alembic history` → ver en qué versión está la BD.

La BD (`.db`) NO va a git; las **migraciones SÍ** (son el historial reproducible del esquema).

### Las 3 capas: Modelo -> Migración -> Base de datos
- **Modelo** (clase Python con `table=True`) = el plano de la tabla.
- **Migración** (archivo de Alembic con `upgrade()`/`downgrade()`) = la orden de construcción/reversión.
- **Base de datos** = la tabla real. Flujo: escribes el modelo -> `alembic revision --autogenerate` (compara modelo vs BD y genera la migración) -> `alembic upgrade head` (la aplica).

### Opciones de `Field` en un modelo
- `primary_key=True` → clave primaria (id único). Con `int | None` + `default=None`, la BD asigna el id sola.
- `unique=True` → no se repite.
- `index=True` → índice para buscar rápido.
- `max_length=N` → tope de caracteres.
- `default=valor` → valor por defecto fijo.
- `default_factory=funcion` → valor calculado **en el momento** de crear la fila (ej. `lambda: datetime.now(timezone.utc)` para la fecha de creación; con `default=` todas saldrían iguales).

### `render_as_batch` (SQLite)
SQLite no soporta bien `ALTER TABLE`; Alembic usa "batch mode" para recrear la tabla al modificarla. Se activa con `render_as_batch=True`.

## 12. Plantillas y rutas (Jinja2 + Router)

### Plantillas Jinja2
- `Jinja2Templates(directory="app/templates")` renderiza HTML. **Escapa automáticamente** las variables → anti-XSS.
- Sintaxis: `{{ variable }}` imprime un valor (escapado); `{% ... %}` es lógica (`if`, `for`, `extends`, `block`).
- **Herencia:** `base.html` define el esqueleto con `{% block content %}{% endblock %}` (huecos); las hijas hacen `{% extends "base.html" %}` y rellenan los bloques. El layout se escribe una vez y se reutiliza.
- En FastAPI: `templates.TemplateResponse(request, "pagina.html", {"var": valor})`.

### Router, Form y redirección
- `APIRouter()` agrupa rutas en un módulo; se conecta con `app.include_router(router)`.
- `Form(...)` recibe un campo de un formulario HTML (necesita `python-multipart`).
- `RedirectResponse(url, status_code=303)` redirige tras un POST exitoso (patrón **POST-redirect-GET**: evita reenviar el formulario si recargas).

## 10. Testing (pytest)

### Qué es un test
Código que verifica **automáticamente** que tu código funciona. En vez de probar a mano en el navegador, lo corres en segundos. Se crece *junto* con el código: cada feature nueva trae su test.

### `assert`
La instrucción clave: `assert <condicion>`. Si la condición es verdadera, el test pasa; si es falsa, falla (rojo) y te dice qué esperaba vs qué obtuvo.

### TestClient
FastAPI trae un `TestClient` que llama a tu app **en memoria**, sin levantar un servidor real → tests rápidos. Simula peticiones: `client.get("/health")`.

### Cómo descubre pytest los tests
pytest busca solo los archivos `test_*.py` y las funciones `test_*()`. Se corre con `uv run pytest`.

### pythonpath
Para que los tests puedan importar `app`, se configura en `pyproject.toml`:
```toml
[tool.pytest.ini_options]
pythonpath = ["."]
```

## 11. Autenticación y sesiones (Fase 2)

### Modelo `Usuario` con hash Argon2
- **Modelo** = clase Python que representa una **tabla** (SQLModel). `Usuario` guarda los usuarios.
- **Hash** = la contraseña pasada por una "trituradora" de **un solo sentido**. NUNCA se guarda la contraseña real; se guarda el hash. Para verificar el login, se tritura lo que el usuario escribe y se comparan los hashes. No se puede revertir.
- **Argon2** = el algoritmo de hashing moderno y seguro que usamos. Deliberadamente lento/pesado para resistir fuerza bruta.
- Idea clave: si roban la BD, se llevan hashes inútiles, no contraseñas. Hashing ≠ cifrado (el cifrado es reversible; el hash no).
- **Anatomía del hash:** `$argon2id$v=19$m=65536,t=3,p=4$<salt>$<hash>` → variante, versión, memoria (64 MB), iteraciones, paralelismo, salt aleatorio y el hash. El hash guarda sus propios parámetros, así `verify` sabe recrearlo.
- **Salt:** valor aleatorio por contraseña → dos usuarios con la misma clave tienen hashes distintos (impide tablas precalculadas). Argon2 lo mete solo.
- **Librería `argon2-cffi`:** `PasswordHasher().hash(pwd)` genera el hash; `.verify(hash, pwd)` **lanza `VerifyMismatchError`** si no coincide (no devuelve False) → se envuelve en try/except.

### Login, sesiones y cookies seguras
- HTTP es **stateless** (sin memoria): cada petición es independiente.
- **Sesión** = la memoria del servidor de que "este visitante ya se identificó".
- **Cookie** = dato pequeño que el navegador guarda y reenvía en cada petición. Tras el login, el servidor da una cookie de sesión; el navegador la manda en cada clic; el servidor sabe quién eres. (Analogía: la pulsera del concierto.)
- **Cookies seguras** = flags de protección: **HttpOnly** (JS no la lee → anti robo por XSS), **Secure** (solo HTTPS), **SameSite** (no se envía desde otros sitios → ayuda anti CSRF), **expiración**.

### CSRF y rate limiting (dos defensas distintas)
- **CSRF (Cross-Site Request Forgery)** = un sitio malicioso engaña a tu navegador (que ya tiene tu sesión) para hacer una acción sin tu permiso; tu cookie viaja sola y la petición parece legítima.
  - Protección: **token CSRF** = valor secreto y aleatorio en cada formulario propio. El sitio falso no lo conoce → su petición llega sin token y se rechaza.
- **Rate limiting** = limitar cuántas veces se puede golpear un endpoint en cierto tiempo. En el login frena la **fuerza bruta** (responde `429`). (Analogía: cerradura que se traba con muchas llaves equivocadas.)

### Dependencias (Depends) y guard de login
- Una **dependencia** en FastAPI es una función que corre ANTES del endpoint; se inyecta con `Depends(funcion)`. Sirve para lógica compartida (ej. "¿está logueado?").
- **Guard `usuario_actual`:** dependencia que lee `request.session.get("usuario_id")`. Si no hay sesión → redirige al login (`HTTPException(303, headers={"Location": "/login"})`). Si hay → busca y devuelve el usuario.
- Se protege una ruta poniéndola como parámetro: `usuario: Usuario = Depends(usuario_actual)`.
- `session.get(Modelo, id)` busca un registro por su clave primaria.

### CSRF manual (patrón synchronizer token)
1. Se genera un token aleatorio (`secrets.token_urlsafe`) y se guarda en la sesión.
2. Se incluye como campo oculto en cada formulario: `<input type="hidden" name="csrf_token" value="{{ csrf_token }}">`.
3. En cada POST se compara el token enviado con el de la sesión; si no coincide → `403`.
- Comparar con **`secrets.compare_digest`** (tiempo constante), no con `==`, para evitar *timing attacks*.

### Rate limiting (slowapi)
Limita cuántas peticiones puede hacer una IP en un tiempo. Frena la fuerza bruta en el login.
- `Limiter(key_func=get_remote_address)` cuenta por IP.
- Se registra en la app: `app.state.limiter = limiter` + `add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)`.
- Se aplica a una ruta con el decorador `@limiter.limit("5/minute")` (debajo de `@router.post`). Al pasarse → `429 Too Many Requests`.

### Alta de cuentas por el admin
Crear cuentas nuevas solo lo hace el admin (Nerio, flag `es_admin`). Sin registro público → menos superficie de ataque, sin verificación por email ni bots. Para ≤10 usuarios conocidos es más simple y seguro.

## 7. Modelado de datos

### Guarda lo que no cambia, deriva lo que cambia
La **edad** NO se almacena: se guarda la **fecha de nacimiento** (no cambia) y la edad se **calcula** al mostrarla. Si guardaras la edad, mañana estaría desactualizada.

### Clave única estable
Cada res lleva un **ID único automático** como clave confiable. El **nombre** es solo un campo más (no es único ni estable). La foto ayuda a identificar visualmente reses con el mismo nombre.

### Soft delete
Marcar un registro como "vendida/muerta" en vez de borrarlo de verdad (columna `estado_vida`). Conserva el historial.

### Campos de auditoría
`created_at` y `updated_at` en cada registro: cuándo se creó y cuándo se modificó por última vez.

---

## 8. FastAPI — estructura y arranque

### Estructura en capas (carpeta `app/`)
- `app/main.py` → crea la app FastAPI (punto de entrada)
- `app/core/` → configuración, seguridad, utilidades centrales
- `app/routers/` → definen las rutas/endpoints (reciben requests)
- `app/services/` → lógica de negocio
- `app/models/` → modelos de datos (tablas de la BD)
- `app/templates/` → plantillas HTML (Jinja2)
- `app/static/` → CSS, imágenes, JS

### `__init__.py`
Archivo (normalmente vacío) que marca una carpeta como **paquete de Python**, para poder importar desde ella (ej. `from app.core import config`).

### Crear la app y un endpoint
```python
from fastapi import FastAPI
app = FastAPI(title="...")

@app.get("/health")
def health():
    return {"status": "ok"}
```
- `@app.get("/health")` → decorador: registra que un GET a `/health` ejecuta esa función.
- Devolver un `dict` → FastAPI lo convierte a JSON automáticamente.

### Arrancar el servidor
```bash
uv run uvicorn app.main:app --reload
```
- `uv run` → dentro del entorno del proyecto.
- `app.main:app` → del archivo `app/main.py`, toma el objeto `app`.
- `--reload` → reinicia solo al cambiar el código (solo en desarrollo).

### Puerto
Un **puerto** es como un "canal" numerado de tu computadora por donde una app escucha. El servidor de desarrollo usa el `8000` por defecto (`http://127.0.0.1:8000`). Solo una app puede usar un puerto a la vez: si otro programa (ej. otro servidor) ya ocupa el 8000, usa otro con `--port 8001`. `127.0.0.1` (= `localhost`) significa "mi propia máquina".

### Documentación automática
FastAPI genera sola una interfaz interactiva en `/docs` (Swagger UI) con todos tus endpoints. Gratis.

### El ciclo petición → respuesta (request/response)
El patrón base de toda app web:
1. El navegador manda una **petición HTTP** (ej. GET a `/health`).
2. El servidor (uvicorn) la recibe.
3. FastAPI empareja la URL con la función decorada (`@app.get("/health")`).
4. La función se ejecuta y **devuelve** un valor.
5. FastAPI lo convierte a JSON (o HTML) y lo manda de vuelta.
6. El navegador muestra la respuesta.

Métodos HTTP comunes: **GET** (leer), **POST** (crear/enviar formulario), **PUT/PATCH** (actualizar), **DELETE** (borrar).

### Códigos de estado HTTP
Número de 3 dígitos que resume cómo le fue a una petición. El **primer dígito** = la familia:
- **1xx** informativo (raro) · **2xx** éxito · **3xx** redirección · **4xx** error del cliente · **5xx** error del servidor.

Regla de oro al depurar: **4xx = culpa de quien pide** (datos/sesión/permisos), **5xx = bug en tu backend**.

Los que se usan en este proyecto:
| Código | Significado |
|--------|-------------|
| 200 OK | Todo bien |
| 201 Created | Se creó un recurso (ej. una res) |
| 204 No Content | Éxito sin contenido (ej. borrado) |
| 303 See Other | Redirección típica tras login |
| 400 Bad Request | Petición mal formada |
| 401 Unauthorized | No has iniciado sesión |
| 403 Forbidden | Logueado pero sin permiso → **el del IDOR** (res de otro usuario) |
| 404 Not Found | No existe la página/recurso |
| 405 Method Not Allowed | Método HTTP equivocado |
| 422 Unprocessable Entity | Falló la validación de Pydantic (FastAPI lo usa mucho) |
| 429 Too Many Requests | **Rate limiting** (login con muchos intentos) |
| 500 Internal Server Error | Bug en tu código |
| 503 Service Unavailable | Servidor caído/saturado |

### Endpoint
Una **dirección (URL) específica** de tu app que hace algo cuando alguien la visita. En `@app.get("/health")`, `/health` es un endpoint. Analogía: tu app es un edificio y cada endpoint es una **puerta** con su propósito (`/login`, `/reses`, `/reses/5`...). Detrás de cada puerta hay una función que atiende la petición.

**En seguridad:** cada endpoint es un **punto de entrada** = parte de la **superficie de ataque**. Proteger endpoints = exigir login en las puertas privadas, validar lo que entra, rate limiting. Un endpoint sin protección es una puerta abierta.

---

## 8. Frontend y diseño

### Archivos estáticos y `app.mount`
Los **archivos estáticos** son archivos que el servidor entrega *tal cual*, sin procesarlos: imágenes, hojas de estilo (CSS), fuentes, iconos. Se llaman "estáticos" porque no cambian según el usuario (a diferencia de una página HTML dinámica, que se arma al momento con los datos de cada quien).

Para servirlos en FastAPI se **monta** una carpeta:
```python
app.mount("/static", StaticFiles(directory="app/static"), name="static")
```
**Montar** = enchufarle a la app una mini-aplicación que se encarga de una ruta completa. Aquí: *todo lo que empiece por `/static/` lo maneja `StaticFiles` sirviendo archivos de `app/static`*. Regla de oro: `app.mount(...)` va **después** de `app = FastAPI(...)` (no puedes usar `app` antes de crearlo).

### Páginas dinámicas (Jinja2)
"Dinámico" significa que el HTML se **arma en el momento** con tus datos, no es un archivo fijo. `inicio.html` dice `Hola, {{ usuario.nombre }}` → Jinja2 reemplaza `{{ usuario.nombre }}` por el nombre real. Lo mismo con tu futura lista de reses.

### CSP y fuentes locales (self-hosting)
Nuestra cabecera de seguridad **CSP** (`default-src 'self'`) dice: *"solo carga recursos de mi propio servidor"*. Eso **bloquea** fuentes o estilos traídos de fuera (ej. Google Fonts por enlace). Solución alineada con la seguridad: **descargar las fuentes y guardarlas en el proyecto** (`app/static/fonts/`) y declararlas con `@font-face`. Ventajas: respeta la CSP, más rápido, y funciona sin internet.

### CSS: variables y clases
- **Variables CSS** (`--verde: #325636;` dentro de `:root`) = guardar un valor una vez y reutilizarlo (`color: var(--verde)`). Si cambias el tono, cambia en toda la web desde un solo lugar.
- **Clases** (`.btn`, `.card`) = estilos con nombre que se aplican a cualquier elemento con `class="btn"`. Reutilizables.
- **Mobile-first**: se diseña primero para el teléfono (columna angosta, botones amplios para el dedo) y luego se adapta a pantallas grandes.

### Flujo de diseño de marca
1. Sacar la **paleta** real del logo (muestrear los colores del PNG).
2. Elegir **tipografías** con carácter pero legibles (aquí: Fraunces para títulos, Mulish para el cuerpo).
3. Comprometerse con una **dirección estética** clara (la nuestra: "Hacienda" — verde bosque, dorado sello, crema papel).
4. Optimizar imágenes para web (el logo pasó de 3.8 MB a 223 KB recortando el margen y redimensionando).

---

## 9. Python más allá de lo básico

### Decoradores (el `@`)
Un **decorador** es una función que **envuelve a otra función para darle un poder extra**, sin modificarla por dentro. Se escribe con `@` justo encima de la función.

Clave: en Python **una función es un objeto** (se puede guardar en variables y pasar a otras funciones). El decorador aprovecha eso.

Estas dos formas son idénticas:
```python
@pytest.fixture
def client():
    return TestClient(app)

# equivale a:
def client():
    return TestClient(app)
client = pytest.fixture(client)   # el @ es "azúcar sintáctico" de esto
```

El `@` toma tu función, se la pasa a otra herramienta y se queda con el resultado. Ejemplos que usamos en el proyecto:
- `@app.get("/health")` → FastAPI: "cuando pidan GET /health, llama a esta función".
- `@router.post("/login")` → "cuando hagan POST /login, usa esta función".
- `@limiter.limit("5/minute")` → "limita esta función a 5 llamadas por minuto".
- `@pytest.fixture(autouse=True)` → pytest: "esta función es un ayudante (fixture); aplícalo a todos los tests".

**Analogía:** tu función es el regalo; el decorador es el papel de envolver — el contenido es el mismo, pero viene con una presentación/poder extra.

### Fixtures (pytest)
Un **fixture** es una función que **prepara algo que los tests necesitan** (una base de datos limpia, un cliente HTTP, un usuario de prueba). pytest los inyecta automáticamente al test que los pida (poniendo su nombre como parámetro).
- `autouse=True` → se aplica a todos los tests sin pedirlo.
- El `yield` dentro de un fixture separa el **antes** (preparar) del **después** (limpiar): lo de arriba del `yield` corre antes del test, lo de abajo después.

### Base de datos de prueba (aislamiento)
Los tests **nunca** deben tocar la base de datos real. Se usa una BD aparte (`test.db`) que se crea vacía antes de cada test (`SQLModel.metadata.create_all`) y se borra después (`drop_all`). Se logra plantando `os.environ["DATABASE_URL"]` **antes** de importar la app (las variables de entorno mandan sobre el `.env`), porque el `engine` se crea al importar.

---

## 10. Relaciones, evolución del esquema y datos calculados

Conceptos aprendidos construyendo el inventario de reses (Fase 3).

### Llave foránea (foreign key)
Una columna que **apunta al `id` de otra fila** (de la misma u otra tabla). Es cómo se conectan las tablas. Ej.: `usuario_id` en `res` apunta a `usuario.id` → cada res "pertenece" a un usuario.
```python
usuario_id: int = Field(foreign_key="usuario.id", index=True)
```
El `index=True` acelera las búsquedas por esa columna ("dame las reses del usuario 3").

### Auto-referencia (self-reference)
Una tabla puede tener una llave foránea **hacia sí misma**. Así modelamos la **genealogía**: `madre_id` y `padre_id` de una res apuntan a `res.id` (otra res).
```python
madre_id: int | None = Field(default=None, foreign_key="res.id")
```
Sirve para árboles: linaje del ganado, organigramas, categorías con subcategorías. La relación inversa (los "hijos") sale gratis: buscar las reses cuyo `madre_id`/`padre_id` apunta a esta.

### Campos opcionales (nullable)
`x: int | None = Field(default=None)` → el campo **puede quedar vacío** (NULL en la BD). Lo usamos para que una res se pueda guardar "solo con el nombre" y completar el resto después. En SQL, la columna es `nullable=True`.

### Evolución del esquema (migraciones sobre tablas que ya existen)
Cuando una tabla **ya tiene datos** y quieres **agregar un campo**, no borras nada: creas **otra migración** que solo añade la columna.
```bash
uv run alembic revision --autogenerate -m "agrega estado_productivo a res"
uv run alembic upgrade head
```
Alembic compara tu modelo con la BD, detecta la diferencia (`Detected added column`) y genera el paso. Cada migración es un escalón; la BD sube de escalón en escalón **sin perder** lo que ya tenía. Para esto sirve tener migraciones desde el día 1.

### Datos calculados vs guardados (una sola fuente de verdad)
La **categoría** (Becerro, Maute, Novillo, Toro...) depende de la **edad** y el **sexo**. En vez de *guardarla* y tener que actualizarla, la **calculamos al vuelo** desde la fecha de nacimiento cada vez que se muestra (`categoria_por_edad`). Ventaja: **se actualiza sola** con el tiempo, sin tareas programadas — un becerro "se vuelve" maute a los 9 meses por sí solo.
- Regla general: si un dato **se deduce** de otros, **calcúlalo**, no lo dupliques. Un solo lugar que manda = **una sola fuente de verdad** (menos errores, nada que se desincronice).
- Excepción: dejamos un override manual (columna `categoria`) para casos especiales o cuando falta la fecha.

### No confiar solo en lo visual (validar en el servidor)
El campo "estado productivo" se muestra/oculta con JavaScript según el sexo, pero **el backend decide de verdad** si se guarda (solo para hembras Novilla/Vaca). Regla de seguridad: el navegador (HTML/JS) se puede manipular; **la regla que importa va siempre en el servidor**.

### JavaScript ligero y la CSP
Para el dinamismo (mostrar/ocultar un campo) usamos un poco de JavaScript: escuchar un evento (`addEventListener`) y cambiar el estilo de un elemento. Pero nuestra **CSP** (`default-src 'self'`) **bloquea el JS escrito dentro del HTML** (inline). Solución: poner el script en un **archivo aparte** servido desde `/static/js/` (igual que las fuentes). Más seguro y ordenado.

---

## 11. Editar registros y patrones de formularios

### Crear vs editar: reutilizar el servicio
Para **editar** no hacemos un `INSERT` nuevo, sino que **cargamos la fila existente, cambiamos sus campos y guardamos**. La función `actualizar_res(session, res, ...)` recibe la res **ya cargada** (con `obtener_res`, que verifica dueño → **anti-IDOR gratis**), le reasigna los atributos y hace `commit`. Al editar también marcamos `updated_at = datetime.now(timezone.utc)` para saber cuándo se tocó por última vez.

### PRG — Post/Redirect/Get
Al **guardar** con un `POST`, en vez de devolver el HTML directamente, hacemos un **redirect** (`RedirectResponse(..., status_code=303)`) a la página de detalle (`GET`). ¿Por qué? Si devolviéramos HTML tras el POST y el usuario **recarga (F5)**, el navegador **reenvía el formulario** y guardaría dos veces. Con el redirect, la barra del navegador queda en un `GET` y recargar es inofensivo. El código **303 See Other** le dice al navegador "ahora ve a esta otra URL con GET".

### Formularios que llegan como texto
Todo lo que envía un `<form>` llega como **texto** (string), aunque en la BD sea un número. Por eso los `id` de madre/padre (`madre_id`, `padre_id`) los convertimos con `int(...)` (o `None` si vienen vacíos) antes de guardarlos. Regla: **nunca confíes en el tipo** de lo que llega del formulario; conviértelo tú.

### Precargar el formulario de edición
La diferencia visible entre "crear" y "editar" es que el de editar llega con los campos **rellenos**. En Jinja: `value="{{ res.nombre }}"` en los inputs, y en los `<select>` marcamos la opción activa con `{% if res.sexo == 'M' %}selected{% endif %}`. Para la fecha, el input `type="date"` necesita formato `YYYY-MM-DD`: `res.fecha_nacimiento.strftime('%Y-%m-%d')`.

### Rutas sensibles a mayúsculas
Las rutas del servidor distinguen mayúsculas: `/login` **no es** `/Login`. (Nos pasó probando desde el teléfono: el iPhone autocapitalizaba y pedía `/Login` → 404.) Los **logs de uvicorn** muestran cada petición con su ruta y código (`GET /Login 404`), y son la mejor herramienta para diagnosticar. Truco para ver la app en el móvil sin errores de tipeo: **arrancar con `--host 0.0.0.0`** y entrar por **QR**.

### Una función reutilizada (DRY) y macros de Jinja
El árbol genealógico necesita resolver "¿quién es la madre/padre de X?" para 6 posiciones (2 padres + 4 abuelos). En vez de repetir ese `if` seis veces, lo pusimos en **una sola función** `resolver_ascendiente(...)` y la llamamos 6 veces. Es el principio **DRY** (*Don't Repeat Yourself*): una regla, un solo lugar. En la **vista** hicimos lo mismo con un **macro de Jinja** (`{% macro nodo(...) %}`): un trozo de HTML parametrizado que se invoca varias veces, en lugar de copiar-pegar el `<div>` de cada nodo. Menos código = menos errores y un solo sitio que cambiar.

### Construir texto sin separadores sobrantes
Para mostrar "Vaca · 4 años · ♀" sin que sobre un " · " cuando falta un dato, armamos una **lista** solo con las partes que existen y la unimos con `partes | join(' · ')`. Patrón útil: recolecta lo que hay, luego únelo — en vez de concatenar con condicionales frágiles.

### Soft delete (borrado suave) y lista blanca
Cuando una res se vende o muere **no la borramos**: cambiamos su `estado` a `vendida`/`muerta` y la ocultamos de la lista (que filtra por `activa` por defecto). Así se **preserva la genealogía y el historial** — una res vendida sigue siendo la madre registrada de sus hijos. Borrar de verdad rompería esas referencias. Para decidir el nuevo estado usamos una **lista blanca** (`ESTADOS = ["activa","vendida","muerta"]`): si lo que llega del formulario no está en ella, respondemos 400. Validar contra una lista de valores permitidos (en vez de aceptar cualquier texto) es una defensa básica: el usuario no impone valores arbitrarios.

### Confirmar acciones sensibles (sin JS inline)
Antes de marcar vendida/muerta pedimos confirmación con `window.confirm(...)`. Como la CSP prohíbe `onclick` inline, el diálogo va en un archivo `.js` externo que intercepta el `submit` de los formularios marcados con `data-*` (leemos el mensaje desde `form.dataset.confirm`). Los atributos `data-...` son la forma estándar de pasar datos del HTML al JS sin ensuciar la lógica.

## 12. Dashboard: agregar y contar datos

### Contar en Python cuando el dato es calculado
Para un "censo" (cuántas reses hay de cada tipo) lo natural sería un `GROUP BY` de SQL. Pero aquí **no se puede**: la categoría (Vaca, Becerro…) no vive en una columna, se **calcula al vuelo** desde `fecha_nacimiento + sexo` con `categoria_mostrada(res)`. SQL no conoce esa función. Regla general: **si el criterio de agrupación es un dato derivado (calculado), agrupa en Python**, no en la base de datos. Traemos las filas con UNA consulta y las recorremos contando.

### El diccionario contador
Patrón para contar sin muchos `if`:
```python
conteo[clave] = conteo.get(clave, 0) + 1
```
`dict.get(clave, 0)` devuelve el valor actual, o `0` si la clave aún no existe. Así la primera vez arranca en 0 y suma 1; las siguientes, acumula. Evita tener que inicializar cada categoría a mano.

### Ordenar por el valor (no por la clave)
`sorted(por_categoria.items(), key=lambda par: par[1], reverse=True)` ordena los pares `(nombre, conteo)` por el **segundo** elemento (el conteo), de mayor a menor. El `key=lambda` le dice a `sorted` *por qué campo* comparar; `reverse=True` invierte el orden. Así el grupo más grande (Vacas) sale primero, como en el mockup.

### El router abre y cierra la sesión; el servicio solo consulta
La lógica de conteo (`censo_hato`) recibe una `session` ya abierta y **no** la crea ni la cierra: así es reutilizable y testeable. Quien decide el ciclo de vida de la conexión es el **router** con `with Session(engine) as session:` — se cierra sola al renderizar. Separar "quién abre la conexión" de "quién hace la consulta" mantiene los servicios puros.

### Estado vacío y pluralización en la plantilla
Buen dashboard = pensar los bordes. Si `total_activas == 0`, en vez de una rejilla vacía mostramos un mensaje amable ("Aún no has registrado reses…"). Y para textos como "1 vendida" vs "3 vendidas" usamos una condición Jinja inline: `{{ 's' if n != 1 }}`. Cuidar singular/plural y el estado vacío es lo que separa una interfaz cruda de una pulida.

## 13. Tests del inventario (lo que aprendimos escribiéndolos)

### ¿Qué es un test?
Un **test** es un pequeño programa que **prueba otro programa**. Es código que llama a tu código con una situación conocida y comprueba (`assert`) que la respuesta es la esperada. Ejemplo en palabras: *"si le pido la categoría de una hembra de 5 años, DEBE responder 'Vaca'; si no, avísame"*. No lo revisa un humano abriendo el navegador: lo revisa la máquina, en menos de un segundo, cada vez que se lo pidas (`uv run pytest`).

### ¿Para qué sirve? ¿Por qué lo hacemos?
- **Red de seguridad (lo principal).** El proyecto va a seguir creciendo y vas a tocar código viejo. Sin tests, un cambio inocente puede romper algo lejano y **nadie se entera hasta que el usuario lo sufre**. Con tests, el segundo que rompes algo, `pytest` se pone rojo y te dice exactamente qué. Esto se llama evitar **regresiones** (que algo que ya funcionaba deje de funcionar).
- **Confianza para cambiar.** Poder refactorizar o agregar features sin miedo, porque los tests te avisan si rompiste una regla.
- **Documentación viva.** Leer `test_no_puede_ver_res_de_otro_dueno_por_http` te dice, sin ambigüedad, cómo DEBE comportarse la app. Los tests son ejemplos ejecutables de las reglas del negocio.
- **Probar lo caro/peligroso a mano.** Verificar el anti-IDOR abriendo el navegador con dos usuarios es tedioso y fácil de olvidar. El test lo hace por ti, siempre, gratis.

### ¿Se borran los tests cuando terminamos? — NO
Esta es la clave: **los tests NO se borran. Se quedan para siempre en el repositorio y se corren una y otra vez.** No son scripts de "usar y tirar". Su valor no está en escribirlos hoy, sino en **volver a correrlos mañana, el mes que viene y dentro de un año**, cada vez que cambies algo. Un test borrado es una red de seguridad que quitaste. Viven en la carpeta `tests/`, se versionan con git junto al código, y en proyectos serios se corren **automáticamente** en cada `commit`/`push` (eso se llama CI — integración continua). Regla mental: *código nuevo o cambiado → sus tests viven con él, permanentemente.*

> Ojo, no confundir: los **tests** se quedan. Lo que sí es temporal es la **base de datos de prueba** (`test.db`): el `conftest.py` la crea vacía antes de cada test y la borra al terminar, para que un test no ensucie a otro. Esa limpieza es de los *datos*, no de los tests.

### Anatomía de un test: Arrange–Act–Assert
Todo test tiene 3 momentos: **preparar** los datos, **actuar** (llamar la función/ruta), y **afirmar** (`assert`) que el resultado es el esperado. `assert cond` no hace nada si `cond` es verdadera, pero **detiene el test y lo marca como fallido** si es falsa. Un test sin `assert` no prueba nada.

### Tests deterministas (el "hoy" fijo)
Si la lógica depende de la fecha (la edad, la categoría), pasar la fecha real haría que un test escrito hoy **falle el año que viene**. Solución: inyectar `hoy=date(2026,1,1)` a mano. **Un test debe dar el mismo resultado sin importar cuándo se corre.** Por eso las funciones aceptan un `hoy` opcional: es un "gancho" para poder testearlas. En el censo hicimos lo mismo por otra vía: creamos las reses con `categoria=` explícita, así el conteo no dependía de la fecha.

### Probar el camino feliz Y el que falla
No basta con probar que la función acierta con datos buenos. También probamos qué pasa cuando **falta un dato** (`categoria_por_edad(None, ...)` → `None`). En producción hay registros incompletos; el test garantiza que la app **degrada con elegancia** en vez de romperse.

### Un test = una historia
Cada test prueba una sola cosa y su nombre lo dice (`test_censo_respeta_aislamiento_por_dueno`). Así, cuando algo se rompe, el nombre del test que falla ya te señala dónde mirar. Tests pequeños y bien nombrados = diagnóstico instantáneo.

### Probar la seguridad, no solo la lógica (test anti-IDOR)
El test más valioso del inventario no prueba una cuenta: prueba que **un usuario NO puede ver la res de otro** metiendo su id en la URL (`GET /reses/{id_ajeno}` → 404). Esto se prueba a dos niveles: en el **servicio** (`obtener_res` devuelve `None` a otro dueño) y por **HTTP real** con `TestClient` (login como B, intentar la res de A). Las reglas de seguridad son código como cualquier otro: si no las pruebas, un cambio futuro puede romperlas en silencio.

### `TestClient`: HTTP sin levantar servidor
`TestClient(app)` simula peticiones HTTP reales (con cookies de sesión, redirecciones, etc.) sin abrir un puerto. Perfecto para probar el flujo completo: login → guardar cookie → pedir una ruta protegida → verificar el código de estado.

## 14. Páginas de error propias (exception handlers)

### Qué es un *exception handler*
Es una función que el framework llama **cuando ocurre un error** de cierto tipo, para decidir qué responder. Por defecto FastAPI, ante un 404, devuelve un JSON crudo (`{"detail":"Not Found"}`). Registrando un handler para `HTTPException` interceptamos eso y devolvemos **nuestra** página con la marca. Se registran con `app.add_exception_handler(TipoDeError, funcion)`.

### Reusar UNA plantilla para todos los errores
En vez de `404.html`, `403.html`, `500.html` por separado, usamos **una** `error.html` que recibe `codigo`, `titulo` y `mensaje` como variables. El handler decide qué texto pasarle según el código (un diccionario `MENSAJES`). Menos archivos, un solo lugar que cambiar (DRY).

### Los 3xx NO son errores (respetar las redirecciones)
`HTTPException` no solo se usa para errores: en esta app, "no hay sesión → al login" se hace lanzando `HTTPException(303, Location=/login)`. Si el handler mostrara una página de error para *todo*, rompería ese redirect. Por eso el handler comprueba: si el código es `< 400` y trae un `Location`, devuelve una `RedirectResponse` a ese destino en vez de una página de error. Lección: un mismo mecanismo (excepción) puede significar cosas distintas; el handler debe distinguirlas.

### El 500 y la fuga de información
Cuando ocurre un error **no previsto** (500), **jamás** se le muestra al usuario el detalle técnico (el *traceback*): revelaría rutas de archivos, nombres de variables, versiones… pistas para un atacante. Al usuario solo un mensaje genérico. Pero en **desarrollo** sí queremos ver el traceback para depurar. Patrón profesional: la página amable del 500 **solo se activa en producción** (`if not settings.debug`). En dev, se deja el traceback de FastAPI. Un mismo código, dos comportamientos según el entorno.

### Las cabeceras de seguridad también cubren estas páginas
Como las cabeceras de seguridad se aplican por *middleware* (que envuelve toda la respuesta, incluidas las de los handlers de error), las páginas de error también salen con `X-Frame-Options`, CSP, etc. No hay que hacer nada extra.

## 15. Pulido: accesibilidad, responsive y consistencia CSP

### Foco visible con `:focus-visible` (accesibilidad de teclado)
Quien navega con el teclado (Tab) necesita **ver** dónde está parado. La pseudo-clase `:focus-visible` dibuja un borde de foco **solo cuando el foco viene del teclado**, no al hacer clic con el ratón (que sería molesto). Se lo pusimos a botones, enlaces y checkboxes. Regla de accesibilidad: todo elemento interactivo debe tener un indicador de foco claro y con buen contraste.

### La CSP también bloquea `style=""` inline (no solo `<script>`)
`Content-Security-Policy: default-src 'self'` no solo bloquea el JS inline; también bloquea los **estilos inline** (`style="display:none"`, `style="margin:..."`). El navegador los **ignora**. Teníamos un `style="display:none"` en el campo de estado productivo: la CSP lo ignoraba, así que el campo se veía un instante hasta que el JS lo ocultaba (un "parpadeo"). La solución: mover todo a **clases** en el CSS (`.oculto`, `.hint`, `.mt`) y que el JS **alterne la clase** (`classList.toggle`) en vez de escribir `element.style`. Lección: la CSP empuja a separar contenido (HTML), presentación (CSS) y comportamiento (JS) — que además es buena práctica.

### `element.style` por JS sí funciona con CSP (pero la clase es mejor)
Dato fino: la CSP bloquea el atributo `style` escrito en el HTML, pero **no** bloquea los estilos que el JavaScript asigna con `element.style.x = ...`. Por eso el parpadeo se corregía solo al correr el JS. Aun así preferimos `classList.toggle("oculto")`: es más limpio, reutiliza el CSS y no mezcla presentación dentro del JS.

### Responsive con un breakpoint móvil
El layout ya era de una columna con `max-width`, así que se adaptaba solo. Añadimos un `@media (max-width: 420px)` para afinar en teléfonos angostos: menos padding, tipografías un poco menores, header más compacto. Un *media query* aplica reglas CSS solo cuando se cumple una condición del dispositivo (aquí, ancho ≤ 420px). Mobile-first: el papá usa Android en el campo.

## 16. Agregar un campo y centralizar una regla de negocio

### Añadir una columna: modelo + migración con `server_default`
Agregar un dato nuevo (`prenada`) son dos pasos: (1) declararlo en el **modelo** (`prenada: bool = Field(default=False)`), y (2) una **migración** que altere la tabla real. Al autogenerar, Alembic creó `add_column('prenada', Boolean, nullable=False)` — pero **sin valor por defecto**. Eso rompería al aplicarlo, porque las filas que ya existen quedarían con `NULL` en una columna `NOT NULL`. La solución es `server_default=sa.false()`: le dice a la base de datos "para las filas viejas, pon False". Regla: **al agregar una columna obligatoria a una tabla con datos, siempre define un `server_default`.**

### Booleano guardado vs. estado derivado (el trade-off)
Elegimos un booleano `prenada` (marca manual). Es simple, pero tiene un costo: **hay que apagarlo a mano** cuando la vaca pare (a diferencia de la categoría, que se calcula de la edad y se actualiza sola). Un modelo alternativo sería guardar la *fecha estimada de parto* y **derivar** "está preñada" de esa fecha (se apagaría solo). No lo hicimos porque los datos reales del hato no traen esa fecha. Lección: a veces el patrón "más correcto" no encaja con los datos que existen hoy; se elige lo simple y se deja la puerta abierta.

### Centralizar la regla de negocio (routers delgados)
La regla "estado productivo y preñez solo valen para hembras Novilla/Vaca" antes estaba **repetida** en dos rutas (crear y editar). Código duplicado = si la regla cambia, hay que tocar dos lugares → bug seguro. La movimos a **un solo lugar**:
- El **predicado** de la regla vive en `categorias.py` (`es_reproductiva_cat(sexo, categoria)`), con la tupla `REPRODUCTIVAS = ("Novilla","Vaca")` como única fuente de verdad.
- La **aplicación** de la regla vive en el **servicio** (`_campos_reproductivos`, usado por `crear_res` y `actualizar_res`): si la res no es reproductiva, limpia esos campos.
- Los **routers quedaron más delgados**: solo pasan los datos, ya no calculan ni deciden.

Patrón: *las reglas de negocio van en la capa de servicio/dominio, no en el controlador (router)*. El router recibe la petición y responde; la lógica vive detrás. Menos código, un solo lugar que mantener, y la misma regla garantizada en todos los flujos.

## 17. Preparar el deploy (dev vs. producción)

### La misma app, dos entornos: la config manda
El código no cambia entre tu Mac y el servidor; lo que cambia son las **variables de entorno**. En local, un `.env` con `DEBUG=true` y SQLite. En producción (Render), las mismas variables pero con `DEBUG=False` y una `DATABASE_URL` de PostgreSQL — definidas en el panel, **no** en un archivo. `pydantic-settings` lee primero las variables del sistema (las de Render) y, si no, el `.env`. Así el `.env` (con secretos) nunca sale de tu máquina. Principio: **configuración por entorno, no por código**.

### SQLite en desarrollo, PostgreSQL en producción (paridad)
SQLite es un archivo, perfecto para desarrollar (cero instalación). Pero no sirve para producción con varios accesos: se usa **PostgreSQL**. Gracias a que usamos un **ORM** (SQLModel/SQLAlchemy) y **Alembic**, el mismo código y las mismas migraciones funcionan en ambas bases — solo cambia la `DATABASE_URL`. Ese es el pago de haber usado un ORM desde el día 1 en vez de escribir SQL a mano.

### El detalle que rompe deploys: normalizar la URL
Render entrega la URL como `postgres://...`, pero SQLAlchemy 2.0 **exige** `postgresql+psycopg://...` (para usar el driver psycopg v3). Si no la normalizas, el deploy falla. Lo resolvimos en **un solo lugar** (una propiedad `sqlalchemy_url` en la config) que usan tanto el motor de la app como Alembic. Mismo patrón de siempre: la regla vive en un punto único, no repetida.

### Migraciones en cada despliegue
En producción no corres migraciones a mano. El comando de arranque hace `alembic upgrade head` **antes** de levantar el servidor: así la base de producción siempre tiene el esquema al día con el código que se despliega. Automatizar esto evita el clásico "funciona en mi máquina pero en el servidor falta una tabla".

### `render.yaml` (infraestructura como código)
En vez de configurar el servidor a mano por la web, describimos todo en un archivo `render.yaml`: el servicio web, la base de datos, los comandos de build/arranque y las variables. Ventaja: la infraestructura queda **versionada en git** y es reproducible. Se llama *infrastructure as code*.

---

*Documento vivo — se amplía conforme avanzamos.*
