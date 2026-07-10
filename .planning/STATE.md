# Project State — Administrador La Trinidad

**Status:** in_progress
**Milestone:** v1 — Hato (multi-tenant)
**Current Phase:** 8 — Deploy (EN CURSO — Bloque A ✅ listo, falta Bloque B en Render)
**Next Action:** Fase 8 Bloque B — crear en Render el PostgreSQL + Web Service (Blueprint desde render.yaml), setear env vars, primer deploy. Luego Bloque C: crear admin en prod, verificar HTTPS/HSTS, cargar hato real.
**Last Updated:** 2026-07-10

## Current Position
- Planificación completa: PROJECT.md, REQUIREMENTS.md (17 reqs), ROADMAP.md (8 fases), config.json.
- Construyendo la Fase 1 paso a paso con Nerio (sin agentes).

## Progreso Fase 1 — Cimientos (10 pasos)
1. [x] Instalar uv (0.11.24)
2. [x] `uv init` + fijar Python 3.13 (.venv creado)
3. [x] Instalar deps base (fastapi, uvicorn, sqlmodel, alembic, pydantic-settings, jinja2)
4. [x] Estructura en capas (`app/core,routers,services,models,templates,static`)
5. [x] `app/main.py` con endpoint `/health` — servidor corriendo OK (commit 4361c1f)
6. [x] Configuración + `.env` (pydantic-settings, .env.example) — commit 3565efb
7. [x] Cabeceras de seguridad (middleware) — nosniff, X-Frame, Referrer, CSP, HSTS
8. [x] Base de datos (SQLModel) + Alembic — migracion ae3a76602320, trinidad.db creado
9. [x] pytest + primer test — 2 tests verdes (endpoint + cabeceras)
10. [x] README + commit final de fase

✅ FASE 1 COMPLETA — cimientos listos (FastAPI, seguridad base, BD, tests, README).

## Progreso Fase 2 — Autenticación (10 pasos)
1. [x] Modelo `Usuario` + migración (tabla usuario creada, rev 3b2788bad731)
2. [x] Servicio de contraseñas (Argon2) — hash_password/verify_password + 2 tests
3. [x] Bootstrap del primer admin — script crear_admin, admin 'nerioluis11' (id=1)
4. [x] Sesiones — SessionMiddleware (cookie firmada), itsdangerous
5. [x] Login (página + lógica) — AUTH-01, AUTH-02 ✓ (login funciona en /login)
6. [x] Guard login_required — dependencia usuario_actual, pagina / protegida
7. [x] Logout — AUTH-03 ✓ (boton cerrar sesion, session.clear)
8. [x] CSRF (manual, synchronizer token) + rate limiting (slowapi 5/min en login) — probado (403x5, 429)
9. [x] Alta de cuentas (admin) — USR-02 — guard `admin_actual`, servicio `crear_usuario`, router `admin.py`, página con marca (probado: crea + valida duplicado/clave)
10. [x] Tests de autenticación — conftest.py (BD de prueba aislada, fixtures) + test_auth.py (login ok/mal, guard, CSRF, autorización admin) — 10 tests verdes

✅ FASE 2 COMPLETA — autenticación terminada y probada.

**+ Identidad visual aplicada (adelanto de Fase 7):** logo optimizado (`app/static/img/logo-web.png`), fuentes locales (Fraunces+Mulish), `app/static/css/style.css` (estilo "Hacienda"), estáticos montados en main.py. Login e inicio ya con marca. Nerio aprueba cada página.

## Progreso Fase 3 — Inventario de reses (EN CURSO)
1. [x] Modelo `Res` + migración (genealogía madre/padre, 15 cols, rev fa0153be52fb) + `estado_productivo` (rev 33fa2e5fa2a6)
2. [x] Registrar reses — servicio `reses.py` (crear_res, numero_ya_usado), router `reses.py` (GET/POST /reses/nueva), plantilla `res_form.html` + `res_form.js`. Botón en inicio.
   - [x] Categoría automática por edad+sexo (`app/services/categorias.py`); override manual; estado productivo para hembras Novilla/Vaca. Ver memoria [[res-diseno]].
3. [x] Lista de reses — `GET /reses` con búsqueda + filtros (categoría/sexo/estado), `reses_lista.html` + `lista.js`, servicio `listar_reses`. Categoría/edad calculadas al vuelo. Botón y nav en inicio.
4. [x] Detalle de una res — `GET /reses/{id}` con genealogía (madre/padre links o texto, hijos) + **anti-IDOR** (`obtener_res` verifica dueño → 404), `reses_detalle.html`, servicios `obtener_res`/`hijos_de`. Verificado 200 OK.
5. [x] Editar res (incl. asignar madre/padre) — servicios `actualizar_res`/`candidatos_padres` (Nerio), rutas GET/POST `/reses/{id}/editar` (Nerio) con anti-IDOR + PRG (303), plantilla `res_editar.html` (Claude) con selectores madre/padre + reuso de `res_form.js`. Probado en móvil, OK.
6. [x] Árbol genealógico real (`/reses/{id}/arbol`) — servicio `resolver_ascendiente` (Nerio, reusado 6x), ruta GET (Nerio, anti-IDOR), plantilla `res_arbol.html` (Claude, macro Jinja `nodo`). Abuelos+padres+foco+hijos. Probado OK.
7. [x] Marcar vendida/muerta (soft delete) — servicio `cambiar_estado` + ruta POST `/reses/{id}/estado` (Nerio, lista blanca `ESTADOS`, CSRF, anti-IDOR, PRG), botones en detalle + `acciones.js` (confirmación) + CSS (Claude). Probado OK.
8. [x] Dashboard real en inicio (censo) — servicio `censo_hato` (Nerio: cuenta por estado y por categoría calculada al vuelo, patrón "contar en Python"), router `paginas.py` conectado (Nerio), plantilla `inicio.html` con tarjetas `.stats` + estado vacío + línea vendidas/muertas (Claude), CSS `.seccion-titulo`. Probado OK.
9. [x] Tests de reses — `tests/test_reses.py` (Claude, uno a uno explicado a Nerio): categoría automática (hembras/machos/datos faltantes, con `hoy` fijo), censo (conteo por estado+categoría, aislamiento), crear/soft-delete/`obtener_res` anti-IDOR, y anti-IDOR por HTTP con `TestClient` (404 a res ajena en detalle/editar/árbol). 16 tests verdes en total.

✅ FASE 3 COMPLETA — inventario de reses terminado y probado (registrar, categoría auto, lista/filtros, detalle, editar, árbol genealógico, soft delete, dashboard/censo, tests).

**+ Mejora (2026-07-10): campo `prenada` (preñez).** Booleano en modelo `Res` + migración `b83530d72bb7` (server_default false). Regla centralizada (patrón #2): predicado `es_reproductiva_cat` + `REPRODUCTIVAS` en `categorias.py`, aplicada por `_campos_reproductivos` en el servicio (`crear_res`/`actualizar_res`) → routers más delgados. Frontend: checkbox 🤰 en registrar/editar (bloque hembras), insignia en detalle (chip) y lista (🤰). Solo vale para hembras Novilla/Vaca. Probado (16 tests + verificación de regla). ⚠️ Pendiente: cargar hato real (Excel `Vacas_Finca.xlsx`: 32 vacas, 15 preñadas) — decidir seed vs manual, y ojo con las que no tienen fecha (categoría manual "Vaca" para que la preñez no se descarte).

## Progreso Fase 7 — Pulido estético (EN CURSO)
1. [x] Páginas de error propias 404/403/500 — plantilla única `error.html` (toro + número grande, Claude), `app/core/errores.py` (Claude: exception handlers, respeta 3xx/redirect, 500 amable solo en prod, oculta traceback), `registrar_errores(app)` en `main.py`, CSS `.error-*`. Probado (404/403), 16 tests siguen verdes.
2. [x] Limpiar mockups — borrada `app/static/mockups/`.
3. [x] Validación visible en formularios — repaso: res_form/login/admin ya muestran alertas server-side (ok/advertencia/error con role, repoblado de datos, "guardar de todos modos"). Se quitaron los 3 `style=""` inline de res_form (arregla parpadeo del campo productivo + CSP limpia).
4. [x] Accesibilidad básica — `:focus-visible` en botones/enlaces/checkbox (CSS), labels ya presentes en todos los inputs, alerts con role. Estilos inline eliminados de plantillas (CSP 100% limpia).
5. [x] Repaso responsive — `@media (max-width:420px)` afina header/card/stats/error en teléfonos angostos. res_form.js usa `classList.toggle('oculto')` en vez de style.display.

✅ FASE 7 COMPLETA — pulido estético terminado (páginas de error, mockups limpios, validación visible, accesibilidad de teclado, responsive). 16 tests verdes.
→ Siguiente: Fase 8 (Deploy).

**Diseño de todas las páginas aprobado:** ver `.planning/DISENO-PAGINAS.md`.
**Regla CSP:** nada de JS/CSS inline (ni `style=""` ni `onchange=""`) → todo en `.js`/`.css` externos.
**Reglas de trabajo:** preguntar antes de cada tarea de backend (Nerio o Claude); Nerio aprueba cada página.
**Carga del inventario real:** pendiente — Nerio consulta con su papá (seed de nombres vs papá ingresa por la app).

## Resumen para retomar (post-compactación)
- **Modo de trabajo:** SIN subagentes, mentor paso a paso, Nerio escribe backend / Claude frontend+docs. Cada concepto se explica y se anota en `docs/TEORIA.md`.
- **Correr la app:** `uv run uvicorn app.main:app --reload --port 8001` (puerto 8000 lo ocupa el Django de Nerio, Pentagon Strength). Login en http://127.0.0.1:8001/login
- **Admin actual:** usuario `nerioluis11` (id=1). Contraseña la sabe solo Nerio.
- **Crear admin:** `uv run python -m app.scripts.crear_admin` · **Resetear clave:** `uv run python -m app.scripts.resetear_password`
- **Tests:** `uv run pytest -v` (hay un warning inofensivo de httpx/testclient).
- **Ya construido en auth:** modelo Usuario + migración; passwords Argon2 (`app/core/passwords.py`); sesiones (SessionMiddleware); login/logout (`app/routers/auth.py` + templates login.html/inicio.html); guard `usuario_actual` (`app/core/dependencies.py`) + página `/` protegida (`app/routers/paginas.py`); CSRF (`app/core/csrf.py`); rate limiting (`app/core/ratelimit.py`).
- **Paso 9 (siguiente):** página/endpoint solo-admin para crear cuentas de usuarios nuevos (verificar `usuario.es_admin`), con su plantilla + CSRF. Luego Paso 10: tests de auth.
- **Pendiente futuro:** aplicar la paleta de marca (verde/dorado/crema, ver memoria brand-paleta) en Fase 7; integrar el logo como estático.

Doc de aprendizaje: `docs/TEORIA.md` (se amplía en cada paso).

## Modo de trabajo (importante)
- **Sin subagentes.** Nerio quiere trabajar solo conmigo, paso a paso, entendiendo cada parte para aprender.
- Cada documento/archivo se crea uno por uno, explicando su función y porqué.
- Nerio escribe el backend; Claude el frontend.

## Key Decisions
- Multi-tenant simple desde el día 0: `usuario_id` en cada registro, aislamiento por dueño, protección IDOR. ≤10 usuarios.
- Admin (Nerio) crea las cuentas; sin auto-registro público.
- Mini-flag `es_admin` en vez de RBAC.
- Sesiones server-side (no JWT) en v1.
- Foto en Cloudflare R2 (S3-compatible vía boto3).
- Arquitectura en capas + Alembic para flexibilidad futura.
- Seguridad tejida en cada fase (no es una fase aparte).
- Categoría manual; edad calculada (no almacenada).

## Blockers
- (Ninguno)

## Phase Map (orden de ejecución MVP — reorden 2026-07-03)
**MVP:** 1. Cimientos ✓ · 2. Autenticación+cuentas ← · 3. Inventario (arranca "corto") · 7. Pulido estético (logo) · 8. Deploy
**v2 (después):** 4. Foto · 5. Vacunación · 6. Venta

- Nerio aprueba cada página del frontend antes de darla por hecha; estética basada en el logo (ver memoria alcance-mvp, frontend-aprobacion).
