from app.core.passwords import hash_password, verify_password


def test_el_hash_no_es_la_contrasena():
    h = hash_password("perro123")
    assert h != "perro123"           # el hash NO es la contrasena
    assert h.startswith("$argon2")   # tiene formato de hash Argon2


def test_verify_acepta_la_correcta_y_rechaza_la_incorrecta():
    h = hash_password("perro123")
    assert verify_password("perro123", h) is True
    assert verify_password("gato456", h) is False
