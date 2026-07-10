from datetime import date, datetime, timezone

from sqlmodel import Field, SQLModel


class Res(SQLModel, table=True):
    # Clave primaria: numero interno automatico
    id: int | None = Field(default=None, primary_key=True)

    # Dueno de la res: apunta al usuario. Indexado porque SIEMPRE filtramos por dueno.
    usuario_id: int = Field(foreign_key="usuario.id", index=True)

    # Lo unico obligatorio
    nombre: str = Field(max_length=80, index=True)

    # Numero de hierro del papa (TEXTO por los ceros a la izquierda: "035", "000")
    numero: str | None = Field(default=None, max_length=20)

    # Clasificacion (opcionales, se llenan despues)
    sexo: str | None = Field(default=None, max_length=1)         # "M" o "H"
    categoria: str | None = Field(default=None, max_length=20)   # Vaca, Becerro, ...
    fecha_nacimiento: date | None = Field(default=None)

    # Estado de vida
    estado: str = Field(default="activa", max_length=20)         # activa / vendida / muerta

    # Estado productivo (solo aplica a vacas): En produccion / Escotera
    estado_productivo: str | None = Field(default=None, max_length=20)

    # Preñez (solo aplica a hembras Novilla/Vaca)
    prenada: bool = Field(default=False)

    # Notas libres (preñez, "a media con Nicho", etc.)
    notas: str | None = Field(default=None, max_length=500)

    # --- Genealogia ---
    madre_id: int | None = Field(default=None, foreign_key="res.id")   # madre registrada
    madre_nombre: str | None = Field(default=None, max_length=80)      # madre no registrada
    padre_id: int | None = Field(default=None, foreign_key="res.id")   # padre registrado
    padre_nombre: str | None = Field(default=None, max_length=80)      # padre no registrado

    # Auditoria
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
