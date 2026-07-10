from datetime import datetime, timezone
from sqlmodel import Session, select
from app.models.res import Res
from app.services.categorias import categoria_mostrada, categoria_por_edad, es_reproductiva_cat



def listar_reses(
    session: Session,
    usuario_id: int,
    *,
    texto: str = "",
    sexo: str = "",
    estado: str = "activa",
):
    """Devuelve las reses del usuario (aislamiento por dueño), con filtros.
    El filtro de categoría se aplica aparte porque la categoría se calcula al vuelo."""
    consulta = select(Res).where(Res.usuario_id == usuario_id)
    if estado:
        consulta = consulta.where(Res.estado == estado)
    if sexo:
        consulta = consulta.where(Res.sexo == sexo)
    if texto:
        patron = f"%{texto}%"
        consulta = consulta.where(Res.nombre.ilike(patron) | Res.numero.ilike(patron))
    consulta = consulta.order_by(Res.nombre)
    return session.exec(consulta).all()


def obtener_res(session: Session, res_id: int, usuario_id: int) -> Res | None:
    """Devuelve la res SOLO si existe y es del usuario (aislamiento / anti-IDOR)."""
    res = session.get(Res, res_id)
    if res is None or res.usuario_id != usuario_id:
        return None
    return res


def hijos_de(session: Session, res_id: int, usuario_id: int):
    """Reses del usuario que tienen a esta res como madre o padre."""
    consulta = (
        select(Res)
        .where(
            Res.usuario_id == usuario_id,
            (Res.madre_id == res_id) | (Res.padre_id == res_id),
        )
        .order_by(Res.nombre)
    )
    return session.exec(consulta).all()


def numero_ya_usado(session: Session, usuario_id: int, numero: str | None) -> bool:
    """True si este usuario YA tiene otra res con ese numero. Sirve para avisar."""
    if not numero:
        return False
    existe = session.exec(
        select(Res).where(Res.usuario_id == usuario_id, Res.numero == numero)
    ).first()
    return existe is not None


def _campos_reproductivos(sexo, categoria, fecha_nacimiento, estado_productivo, prenada):
    """Aplica la regla en UN solo lugar: estado_productivo y preñez solo valen
    para hembras reproductivas (Novilla/Vaca). Si no, se limpian.
    Devuelve (estado_productivo, prenada) ya normalizados."""
    cat = categoria or categoria_por_edad(sexo, fecha_nacimiento)
    if es_reproductiva_cat(sexo, cat):
        return estado_productivo, prenada
    return None, False


def crear_res(
    session: Session,
    *,
    usuario_id: int,
    nombre: str,
    numero: str | None = None,
    sexo: str | None = None,
    categoria: str | None = None,
    fecha_nacimiento=None,
    estado: str = "activa",
    estado_productivo: str | None = None,
    prenada: bool = False,
    notas: str | None = None,
) -> Res:
    """Crea una res para un usuario y la guarda."""
    estado_productivo, prenada = _campos_reproductivos(
        sexo, categoria, fecha_nacimiento, estado_productivo, prenada
    )
    res = Res(
        usuario_id=usuario_id,
        nombre=nombre,
        numero=numero,
        sexo=sexo,
        categoria=categoria,
        fecha_nacimiento=fecha_nacimiento,
        estado=estado,
        estado_productivo=estado_productivo,
        prenada=prenada,
        notas=notas,
    )
    session.add(res)
    session.commit()
    session.refresh(res)
    return res


def candidatos_padres(session: Session, usuario_id: int, *, excluir_id: int, sexo: str = ""):
    """Reses del usuario que pueden elegirse como madre/padre.
    Excluye la res que se está editando (no puede ser su propio padre/madre)."""
    consulta = select(Res).where(
        Res.usuario_id == usuario_id,
        Res.id != excluir_id,
    )
    if sexo:
        consulta = consulta.where(Res.sexo == sexo)
    return session.exec(consulta.order_by(Res.nombre)).all()


def actualizar_res(
    session: Session,
    res: Res,
    *,
    nombre: str,
    numero: str | None = None,
    sexo: str | None = None,
    categoria: str | None = None,
    fecha_nacimiento=None,
    estado: str = "activa",
    estado_productivo: str | None = None,
    prenada: bool = False,
    notas: str | None = None,
    madre_id: int | None = None,
    madre_nombre: str | None = None,
    padre_id: int | None = None,
    padre_nombre: str | None = None,
) -> Res:
    """Actualiza los campos de una res existente y guarda."""
    estado_productivo, prenada = _campos_reproductivos(
        sexo, categoria, fecha_nacimiento, estado_productivo, prenada
    )
    res.nombre = nombre
    res.numero = numero
    res.sexo = sexo
    res.categoria = categoria
    res.fecha_nacimiento = fecha_nacimiento
    res.estado = estado
    res.estado_productivo = estado_productivo
    res.prenada = prenada
    res.notas = notas
    res.madre_id = madre_id
    res.madre_nombre = madre_nombre
    res.padre_id = padre_id
    res.padre_nombre = padre_nombre
    res.updated_at = datetime.now(timezone.utc)
    session.add(res)
    session.commit()
    session.refresh(res)
    return res


def resolver_ascendiente(session: Session, res: Res, rol: str, usuario_id: int) -> dict:
    """Resuelve la madre o el padre de una res, para el árbol.
    rol: 'madre' o 'padre'. Devuelve un dict {res, id, nombre}:
      - registrado -> res + id + nombre (se puede enlazar)
      - solo texto -> nombre (id/res en None)
      - nada       -> todo None
    """
    if rol == "madre":
        pid, pnombre = res.madre_id, res.madre_nombre
    else:
        pid, pnombre = res.padre_id, res.padre_nombre

    if pid:
        obj = obtener_res(session, pid, usuario_id)
        if obj:
            return {"res": obj, "id": obj.id, "nombre": obj.nombre}
    if pnombre:
        return {"res": None, "id": None, "nombre": pnombre}
    return {"res": None, "id": None, "nombre": None}


def cambiar_estado(session: Session, res: Res, nuevo_estado: str) -> Res:
    """Soft delete: cambia el estado de la res (activa/vendida/muerta) sin borrarla."""
    res.estado = nuevo_estado
    res.updated_at = datetime.now(timezone.utc)
    session.add(res)
    session.commit()
    session.refresh(res)
    return res


def censo_hato(session: Session, usuario_id: int) -> dict:
    """Censo del hato: cuenta las reses del usuario por estado y,
    entre las activas, por categoría (calculada al vuelo)."""
    reses = session.exec(
        select(Res).where(Res.usuario_id == usuario_id)
    ).all()

    por_estado = {"activa": 0, "vendida": 0, "muerta": 0}
    por_categoria: dict[str, int] = {}

    for res in reses:
        por_estado[res.estado] = por_estado.get(res.estado, 0) + 1
        if res.estado == "activa":
            cat = categoria_mostrada(res) or "Sin categoría"
            por_categoria[cat] = por_categoria.get(cat, 0) + 1

    # Grupo más grande primero (como el mockup: Vacas arriba)
    categorias = [
        {"nombre": nombre, "conteo": conteo}
        for nombre, conteo in sorted(
            por_categoria.items(), key=lambda par: par[1], reverse=True
        )
    ]

    return {
        "categorias": categorias,
        "total_activas": por_estado["activa"],
        "por_estado": por_estado,
    }
