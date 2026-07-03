# Roadmap — Administrador La Trinidad

**Milestone v1 — Hato:** inventario + clasificación + foto + vacunación + venta, **multi-tenant** (≤10 usuarios, datos aislados por dueño).

8 fases ordenadas por dependencia. La **seguridad va tejida en cada fase** (no es una fase aparte).
Cobertura: los 17 requisitos de v1 están mapeados a una fase.

> Principios aplicados (manuales de Nerio): seguridad desde el día 0 · escala para el problema real (≤10 usuarios) · construir por capas sobre el valor central (inventario).

> **Reorden MVP (2026-07-03):** entregar primero algo usable y bonito en producción. Orden de ejecución: **Fase 2 (auth) → Fase 3 (inventario) → Fase 7 (pulido estético) → Fase 8 (deploy)**. Luego, como v2: **Fase 4 (foto) → Fase 5 (vacunación) → Fase 6 (venta)**. El inventario inicial arranca "corto" (subconjunto de funciones que Nerio traerá) y se amplía. Nerio aprueba cada página del frontend antes de darla por hecha; estética basada en el logo.

---

## Fase 1 — Cimientos
**Objetivo:** Un proyecto FastAPI que arranca, con estructura limpia, base de datos y el baseline de seguridad puesto antes de escribir cualquier feature.

**Requisitos:** — (fase de infraestructura; habilita todas las demás)
**Depende de:** nada
**UI hint:** no

**Incluye:**
- Proyecto con `uv`, Python 3.12/3.13 fijado.
- Estructura en capas: `routers/` → `services/` → `models/` → `core/` → `templates/` → `static/`.
- SQLite (dev) con SQLModel + migraciones Alembic.
- `core/config` con carga de `.env` (`.env.example` versionado, `.env` en `.gitignore`).
- Middleware de cabeceras de seguridad (CSP básica, HSTS, X-Frame-Options, X-Content-Type-Options, CORS).
- Manejo de errores sin filtrar detalles; `DEBUG` controlado por entorno.
- pytest configurado; README inicial.

**Criterios de éxito:**
1. La app arranca con `uv run` y responde una página de salud.
2. Una migración Alembic crea y versiona el esquema vacío.
3. Las cabeceras de seguridad aparecen en la respuesta HTTP.
4. Los secretos se leen de `.env`; nada sensible está en el código.

---

## Fase 2 — Autenticación y cuentas
**Objetivo:** Un usuario inicia sesión de forma segura, mantiene su sesión y la cierra; el admin puede crear cuentas para otros usuarios.

**Requisitos:** AUTH-01, AUTH-02, AUTH-03, USR-02
**Depende de:** Fase 1
**UI hint:** sí (login, logout, alta de usuarios)

**Incluye:**
- Modelo `Usuario` (usuario, hash, nombre, `es_admin`, `created_at`).
- Hash con **Argon2**.
- Sesiones server-side con cookies **HttpOnly + Secure + SameSite** y expiración.
- **Tokens CSRF** en todos los formularios POST (manual; FastAPI no lo trae).
- **Rate limiting** en el login (anti fuerza bruta).
- Dependencia `login_required` que protege las rutas privadas.
- Pantalla de admin para crear cuentas (solo `es_admin`).

**Criterios de éxito:**
1. El papá inicia sesión con usuario/clave y permanece logueado al navegar.
2. Cierra sesión y ya no puede entrar a rutas privadas.
3. Un POST sin token CSRF válido es rechazado.
4. Tras varios intentos fallidos, el login aplica rate limiting.
5. El admin crea una cuenta nueva; un no-admin no puede.

---

## Fase 3 — Inventario de reses (valor central)
**Objetivo:** El usuario gestiona el inventario completo de SUS reses, con clasificación y búsqueda, totalmente aislado de otros usuarios.

**Requisitos:** INV-01, INV-02, INV-03, INV-04, INV-05, INV-06, USR-01
**Depende de:** Fase 2
**UI hint:** sí (lista, detalle, formularios)

**Incluye:**
- Modelo `Res` con `usuario_id` (dueño), clasificación (sexo, fecha nac., categoría, estado productivo, ubicación), `estado_vida`, campos de auditoría (`created_at`, `updated_at`).
- Edad **calculada** desde fecha de nacimiento.
- CRUD: crear, listar activas, detalle, editar, soft delete (vendida/muerta).
- Búsqueda/filtro por nombre, estado productivo, categoría, sexo, ubicación.
- **Aislamiento por dueño:** toda consulta filtra por el usuario logueado.
- **Protección IDOR:** verificar propiedad antes de mostrar/editar/borrar.
- Validación Pydantic; ORM (sin SQL crudo); auto-escape Jinja2; índices en columnas filtradas; confirmación de acciones destructivas.

**Criterios de éxito:**
1. El usuario registra una res con toda su clasificación y la ve en su lista.
2. Abre el detalle, edita y los cambios persisten.
3. Marca una res como vendida/muerta y sale de la lista activa sin perder su registro.
4. Busca/filtra y la lista responde correctamente.
5. Un usuario **no** puede ver ni tocar la res de otro (probado con 2 cuentas / URL manipulada).

---

## Fase 4 — Foto de la res
**Objetivo:** El usuario sube y ve la foto de cada res, almacenada de forma segura en Cloudflare R2.

**Requisitos:** FOTO-01
**Depende de:** Fase 3
**UI hint:** sí (subida y visualización de foto)

**Incluye:**
- Integración Cloudflare R2 vía `boto3` (S3-compatible); claves namespaced por usuario.
- **Validación de archivo:** tipo real (no solo extensión), límite de tamaño, re-codificar la imagen para limpiar contenido malicioso, nombre seguro generado.
- La foto se muestra en la página de detalle.

**Criterios de éxito:**
1. El usuario sube una foto y la ve en el detalle de la res.
2. Cambiar la foto reemplaza la anterior.
3. Subir un archivo no-imagen o demasiado grande es rechazado con mensaje claro.
4. La foto sobrevive a un redespliegue (está en R2, no en disco efímero).

---

## Fase 5 — Vacunación
**Objetivo:** El usuario lleva el historial de vacunas de cada res.

**Requisitos:** VAC-01, VAC-02
**Depende de:** Fase 3
**UI hint:** sí (registrar vacuna, ver historial)

**Incluye:**
- Modelo `Vacuna` (relación a `Res`, fecha, tipo) con dueño heredado de la res.
- Registrar una vacuna desde el detalle de la res.
- Listar el historial de vacunas de la res.

**Criterios de éxito:**
1. El usuario registra una vacuna (fecha, tipo) en una res suya.
2. Ve el historial de vacunas en el detalle.
3. El aislamiento por dueño aplica también a las vacunas.

---

## Fase 6 — Venta
**Objetivo:** El usuario registra la venta de una res, ligada a su soft delete.

**Requisitos:** VEN-01
**Depende de:** Fase 3
**UI hint:** sí (formulario de venta)

**Incluye:**
- Modelo `Venta` (relación a `Res`, fecha, precio, comprador).
- Registrar la venta marca la res como vendida (integra con INV-05).

**Criterios de éxito:**
1. El usuario registra una venta (fecha, precio, comprador) y la res queda como vendida.
2. El registro de venta queda asociado a la res y visible en su detalle.
3. El aislamiento por dueño aplica también a las ventas.

---

## Fase 7 — Pulido UI mobile
**Objetivo:** Que todo se vea y se use bien desde el Android del papá, en español y accesible.

**Requisitos:** UI-01
**Depende de:** Fases 2–6
**UI hint:** sí

**Incluye:**
- Diseño mobile-first en español (acentos en la interfaz).
- Páginas 404/500 propias con diseño de marca.
- Feedback en formularios (validación visible), estados de carga, confirmación de acciones destructivas.
- Accesibilidad básica: contraste ≥4.5:1, foco visible, navegación por teclado.

**Criterios de éxito:**
1. Todas las pantallas son cómodas de usar en un teléfono.
2. Un error muestra una página 404/500 propia, no un traceback.
3. Los formularios dan retroalimentación clara al usuario.

---

## Fase 8 — Deploy + endurecimiento de producción
**Objetivo:** La app vive en Render, segura, y el papá la usa de verdad (momento de validación).

**Requisitos:** — (valida todo el milestone)
**Depende de:** Fase 7
**UI hint:** no

**Incluye:**
- Migración SQLite → PostgreSQL en producción (solo config).
- HTTPS + HSTS; `DEBUG=False`; secretos como variables de entorno de Render.
- R2 productivo; `uv pip audit` de dependencias.
- Monitoreo básico (Sentry) y respaldo de la base de datos.

**Criterios de éxito:**
1. La app está accesible por HTTPS en Render y el papá inicia sesión desde su teléfono.
2. No se filtran trazas ni `DEBUG` en producción.
3. Los datos persisten entre redespliegues (Postgres + R2).
4. El papá registra una res real → el milestone queda validado.

---

*Roadmap creado 2026-06-26 · 8 fases · 17 requisitos v1 · multi-tenant simple*
