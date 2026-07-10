"""Cálculo automático de la categoría de una res según su edad y sexo.

Cortes de edad (en meses):
    0–9   : Becerro / Becerra
    9–18  : Maute   / Mauta
    18–30 : Novillo / Novilla
    30+   : Toro    / Vaca

La categoría se CALCULA al vuelo desde la fecha de nacimiento, así se
actualiza sola con el paso del tiempo (sin tareas programadas).
"""
from datetime import date

# Por nivel de edad, el nombre segun el sexo
MACHO = ["Becerro", "Maute", "Novillo", "Toro"]
HEMBRA = ["Becerra", "Mauta", "Novilla", "Vaca"]

# Lista completa para los menus (agrupada por edad, macho/hembra)
TODAS = ["Becerro", "Becerra", "Maute", "Mauta", "Novillo", "Novilla", "Toro", "Vaca"]


def edad_en_meses(fecha_nacimiento: date, hoy: date | None = None) -> int:
    """Cuantos meses completos tiene la res."""
    hoy = hoy or date.today()
    meses = (hoy.year - fecha_nacimiento.year) * 12 + (hoy.month - fecha_nacimiento.month)
    if hoy.day < fecha_nacimiento.day:
        meses -= 1
    return max(meses, 0)


def edad_legible(fecha_nacimiento: date | None, hoy: date | None = None) -> str | None:
    """Edad en texto amigable: '4 años, 3 meses', '5 meses', etc."""
    if not fecha_nacimiento:
        return None
    meses = edad_en_meses(fecha_nacimiento, hoy)
    anios, resto = divmod(meses, 12)
    partes = []
    if anios:
        partes.append(f"{anios} año{'s' if anios > 1 else ''}")
    if resto:
        partes.append(f"{resto} mes{'es' if resto > 1 else ''}")
    return ", ".join(partes) if partes else "recién nacida"


def categoria_por_edad(
    sexo: str | None, fecha_nacimiento: date | None, hoy: date | None = None
) -> str | None:
    """Categoria calculada desde edad + sexo. None si falta algun dato."""
    if not sexo or not fecha_nacimiento:
        return None
    meses = edad_en_meses(fecha_nacimiento, hoy)
    if meses < 9:
        nivel = 0
    elif meses < 18:
        nivel = 1
    elif meses < 30:
        nivel = 2
    else:
        nivel = 3
    tabla = HEMBRA if sexo == "H" else MACHO
    return tabla[nivel]


def categoria_mostrada(res, hoy: date | None = None) -> str | None:
    """La categoria a mostrar: la manual (override/respaldo) si existe;
    si no, la calculada por edad; si no hay datos, None."""
    if res.categoria:
        return res.categoria
    return categoria_por_edad(res.sexo, res.fecha_nacimiento, hoy)


# Categorias en las que una hembra puede estar en produccion o prenada.
REPRODUCTIVAS = ("Novilla", "Vaca")


def es_reproductiva_cat(sexo: str | None, categoria: str | None) -> bool:
    """Regla central (un solo lugar): hembra + categoria reproductiva.
    Trabaja con valores sueltos (sexo, categoria), util al crear/editar."""
    return sexo == "H" and categoria in REPRODUCTIVAS


def es_reproductiva(res, hoy: date | None = None) -> bool:
    """True si es hembra en edad reproductiva (Novilla o Vaca).
    Ahi aplica el estado productivo / escotera / preñez."""
    return es_reproductiva_cat(res.sexo, categoria_mostrada(res, hoy))
