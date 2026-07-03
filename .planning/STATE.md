# Project State — Administrador La Trinidad

**Status:** in_progress
**Milestone:** v1 — Hato (multi-tenant)
**Current Phase:** 1 — Cimientos (COMPLETA) → siguiente: Fase 2
**Next Action:** Fase 2 — Autenticación y cuentas (login, sesiones, CSRF, rate limiting, alta de usuarios)
**Last Updated:** 2026-06-26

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
7. [ ] Logout — AUTH-03 ← AQUÍ
8. [ ] CSRF + rate limiting
9. [ ] Alta de cuentas (admin) — USR-02
10. [ ] Tests de autenticación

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

## Phase Map
1. Cimientos · 2. Autenticación+cuentas · 3. Inventario · 4. Foto · 5. Vacunación · 6. Venta · 7. Pulido UI · 8. Deploy
