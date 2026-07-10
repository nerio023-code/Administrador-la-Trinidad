"""Carga inicial del hato de nestor51 (papá): las 32 vacas del Excel Vacas_Finca.

Datos embebidos (no depende del Excel) para poder correrlo igual en local y en
produccion. Es IDEMPOTENTE: si una vaca (por su numero) ya existe para ese
usuario, la salta. Asi se puede volver a correr sin duplicar.

Uso:
    uv run python -m app.scripts.cargar_vacas [usuario]
    (usuario por defecto: nestor51)

Reglas aplicadas a cada vaca:
- sexo = "H", categoria = "Vaca" (manual, para que la preñez no se descarte y
  se muestre bien aunque no tengan fecha de nacimiento).
- grupo "prenada"    -> prenada = True.
- grupo "produccion" -> estado_productivo = "En producción".
"""
import sys
from datetime import date

from sqlmodel import Session, select

from app.core.database import engine
from app.models.usuario import Usuario
from app.services.reses import crear_res, numero_ya_usado

# (numero, nombre, fecha_nacimiento ISO o None, grupo)
VACAS = [
    ("035", "Mime", None, "prenada"),
    ("411", "Novilla", None, "prenada"),
    ("2103", "Daniela", "2022-10-28", "prenada"),
    ("154", "Lluvia", None, "prenada"),
    ("880", "Mortadela", "2018-08-05", "prenada"),
    ("000", "Catalina", None, "prenada"),
    ("716", "Sardina", "2017-01-30", "prenada"),
    ("261", "Yulis", "2022-06-26", "prenada"),
    ("271", "Yelis", "2022-07-06", "prenada"),
    ("06", "Tigra", None, "prenada"),
    ("156", "Tembladora", None, "prenada"),
    ("361", "Blanca Nieve", None, "prenada"),
    ("66", "Pan Quemao", None, "prenada"),
    ("881", "Mocha", "2018-08-07", "prenada"),
    ("715", "Lali", "2017-01-24", "prenada"),
    ("875", "Mancha", "2018-07-24", "produccion"),
    ("151", "Dorka", None, "produccion"),
    ("152", "Milagro", None, "produccion"),
    ("221", "Carolina", "2022-02-01", "produccion"),
    ("111", "Roxana", "2021-01-08", "produccion"),
    ("992", "La Pinta", "2019-09-27", "produccion"),
    ("2101", "Nelsi", "2021-10-06", "produccion"),
    ("2102", "Paloma", "2022-10-23", "produccion"),
    ("311", "Luzmary", "2023-01-31", "produccion"),
    ("0121", "Yorgelis", "2010-12-18", "produccion"),
    ("158", "Zoraida", None, "produccion"),
    ("181", "Carmen", "2021-08-29", "produccion"),
    ("813", "Rojita", "2018-11-25", "produccion"),
    ("321", "Hilda", "2023-02-24", "produccion"),
    ("312", "Ines", "2023-01-11", "produccion"),
    ("6122", "Yakelin", "2016-12-04", "produccion"),
    ("1122", "Yudis", "2021-12-18", "produccion"),
]


def cargar_vacas(nombre_usuario: str = "nestor51"):
    print(f"=== Cargar {len(VACAS)} vacas para '{nombre_usuario}' ===")
    with Session(engine) as session:
        usuario = session.exec(
            select(Usuario).where(Usuario.usuario == nombre_usuario)
        ).first()
        if usuario is None:
            print(f"ERROR: no existe el usuario '{nombre_usuario}'. Crealo primero.")
            sys.exit(1)

        creadas = 0
        saltadas = 0
        for numero, nombre, fnac, grupo in VACAS:
            if numero_ya_usado(session, usuario.id, numero):
                print(f"  · saltada (numero {numero} ya existe): {nombre}")
                saltadas += 1
                continue
            crear_res(
                session,
                usuario_id=usuario.id,
                nombre=nombre,
                numero=numero,
                sexo="H",
                categoria="Vaca",
                fecha_nacimiento=date.fromisoformat(fnac) if fnac else None,
                estado="activa",
                estado_productivo="En producción" if grupo == "produccion" else None,
                prenada=(grupo == "prenada"),
            )
            creadas += 1

        print(f"Listo: {creadas} creadas, {saltadas} saltadas (usuario id={usuario.id}).")


if __name__ == "__main__":
    nombre = sys.argv[1] if len(sys.argv) > 1 else "nestor51"
    cargar_vacas(nombre)
