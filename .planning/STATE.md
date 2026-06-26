# Project State — Administrador La Trinidad

**Status:** ready_to_plan
**Milestone:** v1 — Hato (multi-tenant)
**Current Phase:** 1 — Cimientos (no iniciada)
**Next Action:** planificar la Fase 1 (`/gsd-plan-phase 1`) o construirla directamente contigo
**Last Updated:** 2026-06-26

## Current Position
- Planificación completa: PROJECT.md, REQUIREMENTS.md (17 reqs), ROADMAP.md (8 fases), config.json.
- Ninguna fase ejecutada todavía. Listo para empezar a construir.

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
