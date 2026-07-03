import secrets

from fastapi import HTTPException, Request, status


def obtener_csrf_token(request: Request) -> str:
    """Devuelve el token CSRF de la sesion, creandolo si no existe."""
    token = request.session.get("csrf_token")
    if token is None:
        token = secrets.token_urlsafe(32)
        request.session["csrf_token"] = token
    return token


def verificar_csrf(request: Request, csrf_token: str) -> None:
    """Rechaza (403) si el token enviado no coincide con el de la sesion."""
    token_sesion = request.session.get("csrf_token")
    if token_sesion is None or not secrets.compare_digest(token_sesion, csrf_token):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token CSRF invalido",
        )
