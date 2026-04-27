from fastapi.testclient import TestClient

client = TestClient(app=None)


def test_health_check():
    from app.main import app
    from fastapi.testclient import TestClient

    c = TestClient(app)
    resp = c.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"
