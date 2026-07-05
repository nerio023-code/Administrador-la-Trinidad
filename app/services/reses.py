from sqlmodel import Session, select

from app.models.res import Res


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
