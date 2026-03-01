def test_register(test_client):
    resp = test_client.post("/api/auth/register", json={
        "email": "new@test.com",
        "password": "pass123",
        "name": "New User",
    })
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == "new@test.com"
    assert data["name"] == "New User"
    assert data["role"] == "owner"


def test_register_duplicate(test_client):
    test_client.post("/api/auth/register", json={
        "email": "dup@test.com", "password": "pass", "name": "Dup",
    })
    resp = test_client.post("/api/auth/register", json={
        "email": "dup@test.com", "password": "pass", "name": "Dup2",
    })
    assert resp.status_code == 400


def test_login(test_client):
    test_client.post("/api/auth/register", json={
        "email": "login@test.com", "password": "pass123", "name": "Login User",
    })
    resp = test_client.post("/api/auth/login", json={
        "email": "login@test.com", "password": "pass123",
    })
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_login_bad_password(test_client):
    test_client.post("/api/auth/register", json={
        "email": "bad@test.com", "password": "pass123", "name": "Bad",
    })
    resp = test_client.post("/api/auth/login", json={
        "email": "bad@test.com", "password": "wrong",
    })
    assert resp.status_code == 401


def test_me(test_client, auth_headers):
    resp = test_client.get("/api/auth/me", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["email"] == "test@test.com"


def test_me_unauthorized(test_client):
    resp = test_client.get("/api/auth/me")
    assert resp.status_code == 401
