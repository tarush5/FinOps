def test_register_success(test_client):
    response = test_client.post("/api/auth/register", json={
        "email": "newuser@example.com",
        "password": "password123",
        "full_name": "New User",
        "company_name": "New Org"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_register_duplicate_email(test_client):
    data = {
        "email": "dup@example.com",
        "password": "password123",
        "full_name": "Dup User",
        "company_name": "Dup Org"
    }
    test_client.post("/api/auth/register", json=data)
    response = test_client.post("/api/auth/register", json=data)
    assert response.status_code == 400

def test_login_success(test_client):
    test_client.post("/api/auth/register", json={
        "email": "login@example.com",
        "password": "password123",
        "full_name": "Login User",
        "company_name": "Login Org"
    })
    response = test_client.post("/api/auth/login", json={
        "email": "login@example.com",
        "password": "password123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password(test_client):
    test_client.post("/api/auth/register", json={
        "email": "wrong@example.com",
        "password": "password123",
        "full_name": "Wrong User",
        "company_name": "Wrong Org"
    })
    response = test_client.post("/api/auth/login", json={
        "email": "wrong@example.com",
        "password": "wrongpassword"
    })
    assert response.status_code == 401

def test_get_me_authenticated(test_client, auth_headers):
    response = test_client.get("/api/auth/me", headers=auth_headers)
    assert response.status_code == 200
    assert "email" in response.json()

def test_get_me_unauthenticated(test_client):
    response = test_client.get("/api/auth/me")
    assert response.status_code in (401, 403)
