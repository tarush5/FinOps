def test_create_client(test_client, auth_headers):
    response = test_client.post("/api/clients/", json={
        "name": "Test Client",
        "industry": "Finance",
        "contact_email": "client@example.com"
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["name"] == "Test Client"

def test_list_clients(test_client, auth_headers):
    test_client.post("/api/clients/", json={
        "name": "List Client",
        "industry": "Retail"
    }, headers=auth_headers)
    response = test_client.get("/api/clients/", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_get_client_detail(test_client, auth_headers):
    create_resp = test_client.post("/api/clients/", json={
        "name": "Detail Client",
        "industry": "Tech"
    }, headers=auth_headers)
    client_id = create_resp.json()["id"]
    response = test_client.get(f"/api/clients/{client_id}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["name"] == "Detail Client"

def test_update_client(test_client, auth_headers):
    create_resp = test_client.post("/api/clients/", json={
        "name": "Update Client",
        "industry": "Tech"
    }, headers=auth_headers)
    client_id = create_resp.json()["id"]
    response = test_client.put(f"/api/clients/{client_id}", json={
        "name": "Updated Client",
        "industry": "Tech"
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Client"

def test_delete_client(test_client, auth_headers):
    create_resp = test_client.post("/api/clients/", json={
        "name": "Delete Client",
        "industry": "Tech"
    }, headers=auth_headers)
    client_id = create_resp.json()["id"]
    response = test_client.delete(f"/api/clients/{client_id}", headers=auth_headers)
    assert response.status_code == 200
    get_resp = test_client.get(f"/api/clients/{client_id}", headers=auth_headers)
    assert get_resp.status_code == 404

def test_client_tenant_isolation(test_client, auth_headers):
    create_resp = test_client.post("/api/clients/", json={
        "name": "Isolation Client",
        "industry": "Tech"
    }, headers=auth_headers)
    client_id = create_resp.json()["id"]

    # create another user in diff org
    test_client.post("/api/auth/register", json={
        "email": "other@example.com",
        "password": "password123",
        "full_name": "Other User",
        "company_name": "Other Org"
    })
    login_resp = test_client.post("/api/auth/login", json={
        "email": "other@example.com",
        "password": "password123"
    })
    other_token = login_resp.json()["access_token"]
    other_headers = {"Authorization": f"Bearer {other_token}"}

    get_resp = test_client.get(f"/api/clients/{client_id}", headers=other_headers)
    assert get_resp.status_code == 404
