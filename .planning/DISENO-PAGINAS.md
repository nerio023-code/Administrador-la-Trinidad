# Diseño de páginas — Administrador La Trinidad

> **Función de este documento:** es el "plano" de cómo se ve y funciona cada pantalla del sistema.
> Se diseña aquí ANTES de programar, para tener una imagen común. Borrador para iterar con Nerio.
> Todo es **mobile-first** (el papá lo usa en su Android). Estilo "Hacienda" (verde/dorado/crema).

---

## Navegación global (en el encabezado verde)

Barra superior presente en todas las páginas privadas:

```
🐂 La Trinidad        Inicio · Reses          [Nombre] ▾
```

- **Inicio** → dashboard. **Reses** → lista. El menú `[Nombre] ▾` despliega "Crear cuenta" (solo admin) y "Cerrar sesión".
- En móvil, los enlaces se compactan.

---

## 1. Inicio (Dashboard)

**Para qué:** lo primero que ve el papá al entrar. Su hato de un vistazo + accesos rápidos.

**Contenido:**
- Saludo.
- **Resumen del hato** (calculado al vuelo, como su censo del cuaderno): contadores por categoría + total.
- Accesos rápidos: "Registrar res", "Ver todas las reses".
- (Futuro) últimas reses agregadas.

```
┌───────────────────────────────┐
│ 🐂 La Trinidad  Inicio·Reses  │
├───────────────────────────────┤
│  Hola, Nestor                 │
│  ───────                      │
│  Tu hato hoy                  │
│  ┌─────┐ ┌─────┐ ┌─────┐      │
│  │ 33  │ │ 14  │ │ 12  │      │
│  │Vacas│ │Bece.│ │Bece.│      │
│  └─────┘ └─────┘ └─────┘      │
│  ...  Total: 63 reses         │
│                               │
│  [ 🐄 Registrar res ]         │
│  [ 📋 Ver todas las reses ]   │
└───────────────────────────────┘
```

---

## 2. Lista de reses

**Para qué:** buscar y recorrer todas SUS reses (aislado por dueño).

**Contenido:**
- Buscador (por nombre o número).
- Filtros: categoría, sexo, estado (activa/vendida/muerta).
- Resultados como **tarjetas** (mejor que tabla en móvil). Cada tarjeta: número + nombre, categoría (calculada) + edad, sexo, estado. Toca una → detalle.
- Contador de resultados + botón registrar.

```
┌───────────────────────────────┐
│  Reses            [+ Registrar]│
│  🔎 [ buscar...            ]   │
│  Filtros: [Categoría▾][Sexo▾]  │
│  63 reses                     │
│  ┌───────────────────────────┐│
│  │ 035 · Griselda        →   ││
│  │ Vaca · 4 años · ♀ · activa││
│  └───────────────────────────┘│
│  ┌───────────────────────────┐│
│  │ 1122 · Tomás          →   ││
│  │ Becerro · 3 m · ♂ · activa││
│  └───────────────────────────┘│
│  ...                          │
└───────────────────────────────┘
```

---

## 3. Detalle de una res

**Para qué:** toda la información de un animal, con su genealogía navegable.

**Contenido:**
- Encabezado: nombre + número, categoría (calculada) + edad, sexo, estado.
- (Futuro: foto)
- Datos: fecha de nacimiento, estado productivo (si aplica), notas.
- **Genealogía:** madre (link/nombre/—), padre (link/nombre/—), hijos (lista de links). Enlace "Ver árbol genealógico".
- Acciones: **Editar** · Marcar **vendida/muerta**.

```
┌───────────────────────────────┐
│  ← Reses                      │
│  Griselda            [Editar] │
│  035 · Vaca · ♀ · 4 años      │
│  ─────────────                │
│  Estado: activa · En producción│
│  Nace: 12/03/2022             │
│  Notas: a media con Nicho     │
│                               │
│  🧬 Genealogía                │
│   👩 Madre:  Rosa (texto)     │
│   👨 Padre:  Pancho  →        │
│   👶 Hijos:  Tomás → · Lía →  │
│   [ Ver árbol genealógico ]   │
│                               │
│  [ Marcar vendida/muerta ]    │
└───────────────────────────────┘
```

---

## 4. Registrar / Editar res

**Para qué:** crear una res nueva (hecho) o editar una existente. Mismo formulario.
- **Editar** llega pre-llenado y añade la sección de **genealogía**: elegir madre (desplegable de hembras) / padre (desplegable de machos) + campo de texto para padre/madre no registrado.
- La categoría se muestra automática (o se ajusta a mano). El campo escotera aparece para hembras.

```
┌───────────────────────────────┐
│  Editar res                   │
│  Nombre* [Griselda        ]   │
│  Número  [035             ]   │
│  Sexo    [Hembra ▾]           │
│  Nacim.  [12/03/2022]         │
│  ...                          │
│  🧬 Genealogía                │
│  Madre  [elige hembra ▾]      │
│         o [nombre a mano   ]  │
│  Padre  [elige macho  ▾]      │
│         o [nombre a mano   ]  │
│  [ Guardar cambios ]          │
└───────────────────────────────┘
```

---

## 5. Árbol genealógico

**Para qué:** ver el linaje de una res de un vistazo (lo que pediste como idea a futuro; lo diseñamos ya).

**Contenido:** la res al centro; hacia arriba sus ancestros (padres, abuelos — 2 generaciones), hacia abajo sus descendientes (hijos). Cada casilla es un link al detalle de esa res. Los no registrados salen como texto sin link.

```
        Abuelos
   ┌────────┐  ┌────────┐
   │ Rosa   │  │ Pancho │      (padres de Griselda)
   └───┬────┘  └───┬────┘
       └─────┬─────┘
        ┌────────┐
        │Griselda│              ← la res
        └───┬────┘
      ┌─────┴─────┐
   ┌──────┐   ┌──────┐
   │Tomás │   │ Lía  │          (hijos)
   └──────┘   └──────┘
```

En móvil, si el árbol es ancho, se puede desplazar horizontalmente, o mostrarlo como lista anidada (con sangrías).

---

## 6. Otras páginas
- **Login** — hecho (tarjeta con logo).
- **Crear cuenta (admin)** — hecho.
- **Error 404 / 500** — con la marca (Fase 7 - pulido).

---

## Principios transversales
- **Aislamiento por dueño** en toda consulta (cada quien ve solo sus reses) + **IDOR** (no ver la res de otro por URL).
- **Confirmar** acciones destructivas (marcar vendida/muerta).
- **Categoría y edad calculadas al vuelo** en todas las vistas.
- Textos en español, botones grandes (dedo), buen contraste.
