from src.app import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.get_json()
    assert payload.get("status") == "ok"


def test_documentos_endpoint():
    client = app.test_client()
    response = client.get("/api/documentos")
    assert response.status_code == 200
    payload = response.get_json()
    assert "documentos" in payload
    assert "categorias" in payload
    assert payload.get("total") == len(payload["documentos"])