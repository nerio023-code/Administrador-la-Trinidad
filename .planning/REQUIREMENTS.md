# Requisitos — Administrador La Trinidad

Requisitos **atómicos y verificables** para v1. Cada uno tiene un ID único (`CATEGORIA-NN`)
que el roadmap mapea a una fase. Marcados `[ ]` hasta que se construyen y validan.

> Convención: "el papá" es el usuario final. Cada requisito describe algo que él
> puede *hacer* y que se puede comprobar con un sí/no.

---

## v1 Requirements

### 🔐 AUTH — Autenticación
- [ ] **AUTH-01**: El papá inicia sesión con usuario y contraseña.
- [ ] **AUTH-02**: El papá permanece logueado entre páginas (sesión persistente).
- [ ] **AUTH-03**: El papá cierra sesión desde cualquier página.

### 👤 USR — Cuentas y aislamiento (multi-tenant)
- [ ] **USR-01**: Cada usuario solo ve y gestiona sus propias reses, vacunas, ventas y fotos (aislamiento de datos por dueño; protección IDOR en el backend).
- [ ] **USR-02**: El administrador (Nerio) crea cuentas para nuevos usuarios (los amigos del papá); no hay registro público.

### 🐄 INV — Inventario y clasificación de reses
- [ ] **INV-01**: El papá registra una res nueva con nombre, sexo, fecha de nacimiento, categoría (becerro/a, maute/a, novillo/a, vaca/toro), estado productivo (productiva/escotera) y ubicación (en la finca / fuera de la finca).
- [ ] **INV-02**: El papá ve la lista de todas sus reses activas.
- [ ] **INV-03**: El papá ve la página de detalle de una res con toda su información y su foto.
- [ ] **INV-04**: El papá edita los datos de una res existente.
- [ ] **INV-05**: El papá marca una res como vendida o muerta sin borrar su historial (soft delete).
- [ ] **INV-06**: El papá busca/filtra reses por nombre, estado productivo, categoría, sexo o ubicación.

### 📷 FOTO — Foto de la res
- [ ] **FOTO-01**: El papá sube o cambia la foto de una res, almacenada en Cloudflare R2.

### 💉 VAC — Vacunación
- [ ] **VAC-01**: El papá registra una vacuna de una res (fecha, tipo).
- [ ] **VAC-02**: El papá ve el historial de vacunas de una res.

### 💰 VEN — Venta
- [ ] **VEN-01**: El papá registra la venta de una res (fecha, precio, comprador).

### 📱 UI — Interfaz
- [ ] **UI-01**: La interfaz es usable desde un teléfono Android (mobile-first, en español).

> Nota transversal: aunque los requisitos dicen "el papá" (usuario arquetipo), aplican a **cualquier usuario**. Todo usuario —el papá y cada cliente— ingresa **él mismo y manualmente** sus reses, su información y sus fotos, y gestiona sus vacunas/ventas. Todos los requisitos de INV, FOTO, VAC y VEN están **acotados al dueño** (ver USR-01). Lo único reservado al admin es crear cuentas (USR-02).

---

## v2 / Diferido

Cosas que importan pero NO entran en v1 (se construyen por capas después):

- Reproducción (montas, partos, genealogía).
- Peso y reportes financieros / contabilidad del hato.
- Reparto/beneficio de reses "a medias" (calcular el monto del socio al vender).
- Soporte offline / PWA y app nativa Android.
- Categoría auto-derivada de edad+sexo.
- Auto-registro público de usuarios (verificación por email, recuperación de contraseña).

---

## Out of Scope (v1)

Exclusiones explícitas, con su razón:

- **RBAC complejo, MFA, WAF, Redis, microservicios** — sobre-ingeniería para una granja familiar.
- **Inteligencia artificial** (ej. reconocer reses por foto) — no en este proyecto por ahora.
- **Migrar datos antiguos** — el control actual es en papel; no hay datos digitales que importar.

---

## Traceability

Mapa requisito → fase. Se llena cuando se cree el ROADMAP.md.

| REQ-ID | Fase | Estado |
|--------|------|--------|
| AUTH-01 | 2 — Autenticación | Pending |
| AUTH-02 | 2 — Autenticación | Pending |
| AUTH-03 | 2 — Autenticación | Pending |
| USR-01 | 3 — Inventario | Pending |
| USR-02 | 2 — Autenticación | Pending |
| INV-01 | 3 — Inventario | Pending |
| INV-02 | 3 — Inventario | Pending |
| INV-03 | 3 — Inventario | Pending |
| INV-04 | 3 — Inventario | Pending |
| INV-05 | 3 — Inventario | Pending |
| INV-06 | 3 — Inventario | Pending |
| FOTO-01 | 4 — Foto | Pending |
| VAC-01 | 5 — Vacunación | Pending |
| VAC-02 | 5 — Vacunación | Pending |
| VEN-01 | 6 — Venta | Pending |
| UI-01 | 7 — Pulido UI | Pending |

---
*17 requisitos v1 · 7 categorías · creado 2026-06-25 · multi-tenant añadido 2026-06-26*
