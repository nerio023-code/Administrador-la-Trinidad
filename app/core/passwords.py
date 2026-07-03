from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# PasswordHasher trae parametros seguros por defecto.
# Lo creamos una sola vez y lo reutilizamos.
_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    """Convierte una contrasena en un hash Argon2 (irreversible)."""
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    """Devuelve True si la contrasena coincide con su hash, False si no."""
    try:
        _hasher.verify(password_hash, password)
        return True
    except VerifyMismatchError:
        return False
