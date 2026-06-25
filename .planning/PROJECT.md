# Administrador La Trinidad

## What This Is

Aplicación web para que el papá de Nerio gestione la granja familiar de ganado **La Trinidad** (~50–200 animales), reemplazando el control en papel por un sistema digital. Es también un **proyecto de aprendizaje**: Nerio escribe el backend para mejorar sus skills de Python y ciberseguridad web, mientras Claude actúa como mentor y construye el frontend.

## Core Value

El papá puede **registrar y consultar el inventario de sus animales** de forma confiable desde su teléfono. Si todo lo demás falla, esto debe funcionar.

## Requirements

### Validated

<!-- Shipped and confirmed valuable. -->

(Nada aún — se valida al desplegar)

### Active

<!-- Current scope. Building toward these. Hipótesis hasta desplegar y validar. -->

**Producto (v1 — Inventario):**
- [ ] El papá puede iniciar sesión con usuario y contraseña (login seguro).
- [ ] El papá puede registrar un animal nuevo (nombre, sexo, fecha de nacimiento, estado).
- [ ] El papá puede ver la lista de todos sus animales activos.
- [ ] El papá puede ver el detalle de un animal individual.
- [ ] El papá puede editar los datos de un animal.
- [ ] El papá puede marcar un animal como vendido o muerto sin borrar su historial (soft delete).
- [ ] La interfaz es usable desde un teléfono Android (mobile-first, en español).

**Aprendizaje (objetivos transversales del proyecto):**
- [ ] Nerio escribe el backend (FastAPI) entendiendo cada pieza.
- [ ] Cada concepto de seguridad se explica y se aplica en código (Argon2, cookies seguras, CSRF, validación, XSS, inyección SQL).
- [ ] Nerio aprende uv, pytest y el flujo de git/GitHub.

### Out of Scope

<!-- Límites explícitos, con razón para no re-agregarlos. -->

- **Soporte offline / PWA en v1** — la señal en el campo es intermitente, pero hacer offline-first es mucho más complejo; v1 es online y se usa con señal/wifi. Offline es fase futura.
- **App nativa de Android en v1** — primero la web; convertir a Android (PWA → Capacitor → nativa) viene después. Construir API-first deja la puerta abierta.
- **Salud/vacunas, reproducción, peso/dinero en v1** — importan, pero se construyen en capas SOBRE el inventario en milestones posteriores.
- **RBAC complejo, MFA, WAF, Redis, microservicios** — sobre-ingeniería para una granja familiar; se reconsidera solo si el proyecto crece mucho.
- **Inteligencia artificial** — este proyecto no usa IA por ahora (posible futuro: reconocer animales por foto).
- **Migrar datos antiguos** — el control actual es en papel; no hay datos digitales que importar.

## Context

- **Usuario final:** el papá de Nerio, **no técnico**, usa **Android en el teléfono**, a veces en el campo con señal intermitente. La interfaz debe ser muy simple y en español.
- **Escala:** ~50–200 animales. Importa la claridad y un rendimiento razonable, no "big data".
- **Identificación de animales:** hoy se identifican por **nombre**, que NO es único. Internamente cada animal lleva un **ID único automático**; el nombre es solo un campo más.
- **Experiencia previa de Nerio:** Python básico; ya usó Flask y Django; tiene una app de fitness (Pentagon Strength) en producción con Django; despliega en **Render** (Railway le dio problemas → evitar Railway).
- **Modo de trabajo:** Nerio escribe TODO el backend; Claude escribe TODO el frontend (HTML/CSS). Cada documento/archivo se crea uno por uno, explicando su función y porqué.
- **Manuales de referencia de Nerio:** aportó manuales de arquitectura, seguridad y UX cuyos criterios aplicables ya se destilaron al baseline de seguridad y a las convenciones del proyecto.

## Constraints

- **Tech stack**: FastAPI + Jinja2/CSS + SQLite→PostgreSQL + SQLModel + login con sesiones (Argon2) — elegido para aprender un framework nuevo (FastAPI), mantener todo en Python, y dejar abierta la futura app Android (API-first).
- **Plataforma del usuario**: web mobile-first para Android — porque el papá usa el teléfono.
- **Seguridad**: baseline obligatorio v1 (Argon2, cookies seguras, CSRF manual —FastAPI no lo trae—, validación Pydantic, auto-escape Jinja2, `.env`, cabeceras) — seguridad desde el día 0, no como parche.
- **Idioma del código**: español sin acentos/ñ en identificadores; interfaz en español con acentos — claridad para Nerio y el dominio, evitando problemas de codificación.
- **Entorno**: `uv` para dependencias; fijar Python estable (3.12/3.13) porque la 3.14 instalada es muy nueva para algunas librerías.
- **Despliegue**: Render (no Railway).

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| FastAPI como framework backend | Nerio ya conocía Flask/Django y quiere aprender algo nuevo y muy demandado; API-first habilita la futura app Android | — Pending |
| Jinja2 + CSS sin HTMX en v1 | Mantener el frontend simple; HTMX se añade después si una recarga completa se siente tosca | — Pending |
| SQLite en dev → PostgreSQL en prod | SQLite es cero-config para aprender; Postgres aguanta varios usuarios al desplegar | — Pending |
| Inventario como v1 (base) | No se puede registrar salud/reproducción sin saber primero qué animal es | — Pending |
| ID único automático + nombre como campo | Los nombres no son únicos ni estables; la base de datos necesita una clave confiable | — Pending |
| Online primero, offline después | Offline-first es mucho más complejo; no morder eso en v1 | — Pending |
| Código en español sin acentos/ñ | Natural para el dominio; sin acentos en identificadores evita problemas de codificación | — Pending |
| uv para el entorno | Moderno y rápido; estándar emergente | — Pending |
| Nerio backend / Claude frontend | Nerio aprende backend y seguridad; no sabe HTML/CSS | — Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-06-25 after initialization*
