from fastapi.testclient import TestClient

from app.main import app

# TestClient llama a la app en memoria, sin levantar un servidor real.
client = TestClient(app)


def test_health_responde_ok():
    """El endpoint /health responde 200 y {"status": "ok"}."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_incluye_cabeceras_de_seguridad():
    """Las respuestas llevan las cabeceras de seguridad del middleware."""
    response = client.get("/health")
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
