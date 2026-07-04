import re


def obtener_csrf(client):
    """Hace GET /login y saca el token CSRF escondido en el HTML."""
    html = client.get("/login").text
    match = re.search(r'name="csrf_token" value="([^"]+)"', html)
    return match.group(1)


def test_login_con_credenciales_correctas(client, admin):
    """Con usuario y clave correctos, el login redirige al inicio."""
    csrf = obtener_csrf(client)
    respuesta = client.post(
        "/login",
        data={
            "usuario": admin["usuario"],
            "contrasena": admin["contrasena"],
            "csrf_token": csrf,
        },
        follow_redirects=False,
    )
    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/"


def test_login_con_clave_incorrecta_falla(client, admin):
    """Con la clave equivocada, el login responde 401 y muestra el error."""
    csrf = obtener_csrf(client)
    respuesta = client.post(
        "/login",
        data={
            "usuario": admin["usuario"],
            "contrasena": "claveMALA",
            "csrf_token": csrf,
        },
    )
    assert respuesta.status_code == 401
    assert "incorrectos" in respuesta.text.lower()


def login(client, usuario, contrasena):
    """Ayudante: inicia sesion en el cliente (deja lista la cookie de sesion)."""
    csrf = obtener_csrf(client)
    return client.post(
        "/login",
        data={"usuario": usuario, "contrasena": contrasena, "csrf_token": csrf},
        follow_redirects=False,
    )


def test_pagina_privada_sin_sesion_redirige_al_login(client):
    """Sin sesion, la pagina de inicio (/) manda al login."""
    respuesta = client.get("/", follow_redirects=False)
    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/login"


def test_login_sin_csrf_valido_es_rechazado(client, admin):
    """Un POST de login con token CSRF invalido se rechaza con 403."""
    respuesta = client.post(
        "/login",
        data={
            "usuario": admin["usuario"],
            "contrasena": admin["contrasena"],
            "csrf_token": "token-invalido",
        },
    )
    assert respuesta.status_code == 403


def test_no_admin_no_puede_crear_cuentas(client, usuario):
    """Un usuario normal no puede entrar a la pagina de crear cuentas: 403."""
    login(client, usuario["usuario"], usuario["contrasena"])
    respuesta = client.get("/admin/usuarios/nuevo")
    assert respuesta.status_code == 403


def test_admin_si_puede_crear_cuentas(client, admin):
    """El admin si puede abrir la pagina de crear cuentas: 200."""
    login(client, admin["usuario"], admin["contrasena"])
    respuesta = client.get("/admin/usuarios/nuevo")
    assert respuesta.status_code == 200
