from sqlmodel import Session, select

from app.models.res import Res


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
    notas: str | None = None,
) -> Res:
    """Crea una res para un usuario y la guarda."""
    res = Res(
        usuario_id=usuario_id,
        nombre=nombre,
        numero=numero,
        sexo=sexo,
        categoria=categoria,
        fecha_nacimiento=fecha_nacimiento,
        estado=estado,
        estado_productivo=estado_productivo,
        notas=notas,
    )
    session.add(res)
    session.commit()
    session.refresh(res)
    return res
