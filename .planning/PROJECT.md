# Administrador La Trinidad

## What This Is

Aplicación web para que el papá de Nerio gestione la granja familiar de ganado **La Trinidad** (~50–200 animales), reemplazando el control en papel por un sistema digital. Es también un **proyecto de aprendizaje**: Nerio escribe el backend para mejorar sus skills de Python y ciberseguridad web, mientras Claude actúa como mentor y construye el frontend.

El usuario principal es el papá, pero se diseña como **multi-tenant simple**: es posible que algunos amigos ganaderos (≤10 usuarios en total) quieran usarlo, cada uno gestionando **su propio hato de forma aislada**. Esto se contempla desde el día 0 a nivel de datos (cada registro tiene dueño) para no tener que migrar después.

## Core Value

El papá puede **registrar y consultar el inventario de sus animales** de forma confiable desde su teléfono. Si todo lo demás falla, esto debe funcionar.

## Requirements

### Validated

<!-- Shipped and confirmed valuable. -->

(Nada aún — se valida al desplegar)

### Active

<!-- Current scope. Building toward these. Hipótesis hasta desplegar y validar. -->

**Producto (v1 — Hato: inventario + foto + vacunación + venta):**
- [ ] El papá puede iniciar sesión con usuario y contraseña (login seguro), mantener la sesión abierta y cerrarla.
- [ ] El papá puede registrar una res nueva con su clasificación: nombre, sexo, fecha de nacimiento, categoría (becerro/a, maute/a, novillo/a, vaca/toro), estado productivo (productiva/escotera) y ubicación (en la finca / fuera de la finca).
- [ ] El papá puede ver la lista de todas sus reses activas.
- [ ] El papá puede ver la página de detalle de una res con toda su información y su foto.
- [ ] El papá puede editar los datos de una res.
- [ ] El papá puede buscar/filtrar reses (por nombre, estado productivo, categoría, sexo o ubicación).
- [ ] El papá puede subir/cambiar la foto de una res (almacenada en Cloudflare R2).
- [ ] El papá puede registrar vacunas de una res (fecha, tipo) y ver su historial.
- [ ] El papá puede registrar la venta de una res (fecha, precio, comprador).
- [ ] El papá puede marcar una res como vendida o muerta sin borrar su historial (soft delete).
- [ ] La interfaz es usable desde un teléfono Android (mobile-first, en español).

> La edad NO se almacena: se calcula a partir de la fecha de nacimiento.

**Aprendizaje (objetivos transversales del proyecto):**
- [ ] Nerio escribe el backend (FastAPI) entendiendo cada pieza.
- [ ] Cada concepto de seguridad se explica y se aplica en código (Argon2, cookies seguras, CSRF, validación, XSS, inyección SQL).
- [ ] Nerio aprende uv, pytest y el flujo de git/GitHub.

### Out of Scope

<!-- Límites explícitos, con razón para no re-agregarlos. -->

- **Soporte offline / PWA en v1** — la señal en el campo es intermitente, pero hacer offline-first es mucho más complejo; v1 es online y se usa con señal/wifi. Offline es fase futura.
- **App nativa de Android en v1** — primero la web; convertir a Android (PWA → Capacitor → nativa) viene después. Construir API-first deja la puerta abierta.
- **Reproducción, peso y reportes financieros en v1** — importan, pero se construyen en capas SOBRE el inventario en milestones posteriores. (Nota: la **vacunación básica** y el **registro de venta** SÍ entran en v1, construidos por capas encima del inventario.)
- **Reparto/beneficio de reses "a medias" en v1** — solo se registra si la res está en la finca o fuera de ella; calcular el reparto al socio se reconsidera después.
- **RBAC (roles), MFA, WAF, Redis, microservicios** — sobre-ingeniería para ≤10 usuarios conocidos; se reconsidera solo si el proyecto crece mucho. (Nota: el **multi-tenant simple** —aislamiento de datos por dueño + un flag `es_admin`— SÍ entra; lo que se descarta es la jerarquía de roles/permisos completa.)
- **Auto-registro público de usuarios en v1** — las cuentas las crea el admin (Nerio) manualmente; sin registro abierto se evita verificación por email, recuperación de contraseña y bots. Se reconsidera si crece la base de usuarios.
- **Inteligencia artificial** — este proyecto no usa IA por ahora (posible futuro: reconocer animales por foto).
- **Migrar datos antiguos** — el control actual es en papel; no hay datos digitales que importar.

## Context

- **Usuario final:** el papá de Nerio, **no técnico**, usa **Android en el teléfono**, a veces en el campo con señal intermitente. La interfaz debe ser muy simple y en español.
- **Usuarios potenciales:** posiblemente algunos amigos ganaderos del papá (≤10 en total). Cada uno gestiona su propio hato, aislado del resto. Nerio (admin) crea las cuentas; no hay registro público.
- **Escala:** ~50–200 animales. Importa la claridad y un rendimiento razonable, no "big data".
- **Identificación de animales:** hoy se identifican por **nombre**, que NO es único. Internamente cada animal lleva un **ID único automático**; el nombre es solo un campo más.
- **Experiencia previa de Nerio:** Python básico; ya usó Flask y Django; tiene una app de fitness (Pentagon Strength) en producción con Django; despliega en **Render** (Railway le dio problemas → evitar Railway).
- **Modo de trabajo:** Nerio escribe TODO el backend; Claude escribe TODO el frontend (HTML/CSS). Cada documento/archivo se crea uno por uno, explicando su función y porqué.
- **Manuales de referencia de Nerio:** aportó manuales de arquitectura, seguridad y UX cuyos criterios aplicables ya se destilaron al baseline de seguridad y a las convenciones del proyecto.

## Constraints

- **Tech stack**: FastAPI + Jinja2/CSS + SQLite→PostgreSQL + SQLModel + login con sesiones (Argon2) — elegido para aprender un framework nuevo (FastAPI), mantener todo en Python, y dejar abierta la futura app Android (API-first).
- **Plataforma del usuario**: web mobile-first para Android — porque el papá usa el teléfono.
- **Seguridad**: baseline obligatorio v1 (Argon2, cookies seguras, CSRF manual —FastAPI no lo trae—, validación Pydantic, auto-escape Jinja2, `.env`, cabeceras, rate limiting en login) — seguridad desde el día 0, no como parche.
- **Multi-tenant**: cada registro (res, vacuna, venta, foto) lleva `usuario_id` (dueño) desde el día 0; toda consulta filtra por el usuario logueado; **protección IDOR obligatoria** (verificar propiedad del recurso en el backend). Sesiones server-side (no JWT) en v1.
- **Flexibilidad**: arquitectura en capas (`routers/` → `services/` → `models/`) + migraciones Alembic + config por entorno — para que añadir features (reproducción, peso) o cambiar de SQLite a Postgres no obligue a reescribir.
- **Idioma del código**: español sin acentos/ñ en identificadores; interfaz en español con acentos — claridad para Nerio y el dominio, evitando problemas de codificación.
- **Entorno**: `uv` para dependencias; fijar Python estable (3.12/3.13) porque la 3.14 instalada es muy nueva para algunas librerías.
- **Despliegue**: Render (no Railway).
- **Almacenamiento de fotos**: Cloudflare R2 (compatible con S3, capa gratuita generosa, sin cobro por descargas) — el disco de Render es efímero y borraría las fotos al redesplegar; R2 las persiste y de paso enseña el patrón estándar S3 (`boto3`).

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
| Foto por res en Cloudflare R2 | Render tiene disco efímero; R2 es gratis, S3-compatible y persiste; enseña el patrón S3 estándar | — Pending |
| Clasificación: estado productivo / sexo / categoría / ubicación | Refleja cómo el papá organiza el hato; categoría manual (su criterio de ganadero) | — Pending |
| Vacunación y venta dentro de v1, por capas | El papá las quiere; se montan SOBRE el inventario para no romper el valor central | — Pending |
| Edad calculada, no almacenada | La fecha de nacimiento no cambia; la edad sí — se deriva para no quedar obsoleta | — Pending |
| Ubicación simplificada (en finca / fuera) | v1 solo necesita saber dónde está la res, no el reparto con el socio | — Pending |
| Multi-tenant simple desde el día 0 (`usuario_id` en cada registro) | Posibles amigos clientes (≤10); meter tenancy después con datos en prod es muy caro | — Pending |
| Admin crea cuentas (sin auto-registro) | ≤10 usuarios conocidos; evita verificación email/recuperación/bots y reduce superficie de ataque | — Pending |
| Mini-flag `es_admin` en vez de RBAC | Solo se necesita "dueño de su hato" + un admin que crea cuentas; RBAC es sobre-ingeniería | — Pending |
| Sesiones server-side (no JWT) | App que renderiza HTML; sesiones son más simples y seguras. JWT se reconsidera al hacer la API para Android | — Pending |
| Arquitectura en capas + Alembic | Flexibilidad: añadir features o migrar la BD sin reescribir | — Pending |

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
*Last updated: 2026-06-26 — multi-tenant simple (≤10 usuarios, aislamiento por dueño, admin crea cuentas)*
