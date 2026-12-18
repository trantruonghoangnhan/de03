from app import app


def test_index():
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Danh" in resp.data


def test_add_user():
    client = app.test_client()
    resp = client.post("/add", data={"name": "Test User PR"}, follow_redirects=True)
    assert resp.status_code == 200
    assert b"Test User PR" in resp.data


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
