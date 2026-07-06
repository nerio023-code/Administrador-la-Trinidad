import re
from datetime import date

from sqlmodel import Session

from app.core.database import engine
from app.services.categorias import categoria_por_edad
from app.services.reses import (
    cambiar_estado,
    censo_hato,
    crear_res,
    obtener_res,
)
from app.services.usuarios import crear_usuario


# ---------- Ayudantes ----------

def _nuevo_usuario(nombre_usuario: str) -> int:
    """Crea un usuario de prueba y devuelve su id."""
    with Session(engine) as session:
        u = crear_usuario(
            session,
            usuario=nombre_usuario,
            nombre="Dueño de prueba",
            contrasena="clave1234",
            es_admin=False,
        )
        return u.id


def _login(client, usuario: str, contrasena: str = "clave1234"):
    """Inicia sesión en el cliente (deja lista la cookie de sesión)."""
    html = client.get("/login").text
    csrf = re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
    client.post(
        "/login",
        data={"usuario": usuario, "contrasena": contrasena, "csrf_token": csrf},
        follow_redirects=False,
    )


def test_categoria_hembra_por_edad():
    """La categoría de una hembra se calcula bien según su edad.
    Usamos un 'hoy' FIJO para que el test no dependa de la fecha real."""
    hoy = date(2026, 1, 1)

    # 0–9 meses -> Becerra (nacida hace 5 meses)
    assert categoria_por_edad("H", date(2025, 8, 1), hoy) == "Becerra"
    # 9–18 meses -> Mauta (hace 12 meses)
    assert categoria_por_edad("H", date(2025, 1, 1), hoy) == "Mauta"
    # 18–30 meses -> Novilla (hace 24 meses)
    assert categoria_por_edad("H", date(2024, 1, 1), hoy) == "Novilla"
    # 30+ meses -> Vaca (hace 5 años)
    assert categoria_por_edad("H", date(2021, 1, 1), hoy) == "Vaca"


def test_categoria_macho_y_datos_faltantes():
    """Los machos usan otra tabla de nombres; y si falta sexo o fecha,
    la categoría no se puede calcular: debe devolver None."""
    hoy = date(2026, 1, 1)

    # Mismo corte de edad, nombres de macho
    assert categoria_por_edad("M", date(2025, 8, 1), hoy) == "Becerro"
    assert categoria_por_edad("M", date(2021, 1, 1), hoy) == "Toro"

    # Sin fecha de nacimiento -> no se puede calcular -> None
    assert categoria_por_edad("M", None, hoy) is None
    # Sin sexo -> tampoco -> None
    assert categoria_por_edad(None, date(2021, 1, 1), hoy) is None


def test_censo_cuenta_por_categoria_y_estado():
    """El censo cuenta las reses por estado, y por categoría solo las activas.
    Usamos categoría explícita para que el conteo no dependa de la fecha real."""
    dueno_id = _nuevo_usuario("dueno_censo")

    with Session(engine) as session:
        crear_res(session, usuario_id=dueno_id, nombre="Vaca 1", sexo="H", categoria="Vaca")
        crear_res(session, usuario_id=dueno_id, nombre="Vaca 2", sexo="H", categoria="Vaca")
        crear_res(session, usuario_id=dueno_id, nombre="Becerro 1", sexo="M", categoria="Becerro")
        crear_res(session, usuario_id=dueno_id, nombre="Vendida", sexo="H", categoria="Vaca", estado="vendida")
        crear_res(session, usuario_id=dueno_id, nombre="Muerta", sexo="M", categoria="Toro", estado="muerta")

        censo = censo_hato(session, dueno_id)

    # Totales por estado (cuenta TODAS)
    assert censo["por_estado"] == {"activa": 3, "vendida": 1, "muerta": 1}
    # Solo las 3 activas entran al total del hato vivo
    assert censo["total_activas"] == 3
    # Categorías: solo activas, ordenadas de mayor a menor (Vaca=2 antes que Becerro=1)
    assert censo["categorias"] == [
        {"nombre": "Vaca", "conteo": 2},
        {"nombre": "Becerro", "conteo": 1},
    ]


def test_censo_respeta_aislamiento_por_dueno():
    """El censo de un dueño NO incluye las reses de otro."""
    dueno_a = _nuevo_usuario("dueno_a_censo")
    dueno_b = _nuevo_usuario("dueno_b_censo")

    with Session(engine) as session:
        crear_res(session, usuario_id=dueno_a, nombre="De A", sexo="H", categoria="Vaca")
        crear_res(session, usuario_id=dueno_b, nombre="De B 1", sexo="H", categoria="Vaca")
        crear_res(session, usuario_id=dueno_b, nombre="De B 2", sexo="M", categoria="Toro")

        censo_a = censo_hato(session, dueno_a)
        censo_b = censo_hato(session, dueno_b)

    assert censo_a["total_activas"] == 1  # A solo ve la suya
    assert censo_b["total_activas"] == 2  # B ve las dos suyas


def test_crear_soft_delete_y_obtener_respeta_dueno():
    """crear_res guarda con dueño y estado 'activa'; cambiar_estado hace soft delete;
    obtener_res solo devuelve la res a su verdadero dueño (anti-IDOR)."""
    dueno_id = _nuevo_usuario("dueno_crud")
    otro_id = _nuevo_usuario("dueno_intruso")

    with Session(engine) as session:
        res = crear_res(session, usuario_id=dueno_id, nombre="Estrella", sexo="H", categoria="Vaca")
        res_id = res.id

        # Nace activa y con su dueño
        assert res.usuario_id == dueno_id
        assert res.estado == "activa"

        # Soft delete: cambia el estado, no borra la fila
        cambiar_estado(session, res, "vendida")
        assert res.estado == "vendida"
        assert session.get(type(res), res_id) is not None  # la fila sigue existiendo

        # obtener_res respeta el dueño
        assert obtener_res(session, res_id, dueno_id) is not None   # su dueño: la ve
        assert obtener_res(session, res_id, otro_id) is None        # otro: NO la ve


def test_no_puede_ver_res_de_otro_dueno_por_http(client):
    """Anti-IDOR de verdad: un usuario logueado NO puede abrir la res de otro
    escribiendo su id en la URL. Debe recibir 404 (ni siquiera 'existe')."""
    # Dueño A con una res
    dueno_a = _nuevo_usuario("http_dueno_a")
    _nuevo_usuario("http_dueno_b")  # dueño B, sin reses
    with Session(engine) as session:
        res = crear_res(session, usuario_id=dueno_a, nombre="Lluvia", sexo="H", categoria="Vaca")
        res_id = res.id

    # B inicia sesión e intenta ver / editar la res de A
    _login(client, "http_dueno_b")
    assert client.get(f"/reses/{res_id}").status_code == 404
    assert client.get(f"/reses/{res_id}/editar").status_code == 404
    assert client.get(f"/reses/{res_id}/arbol").status_code == 404

    # En cambio, A sí puede ver la suya
    _login(client, "http_dueno_a")
    assert client.get(f"/reses/{res_id}").status_code == 200
