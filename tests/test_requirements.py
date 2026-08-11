def test_create_requirement(test_client, auth_headers):
    # Need a client first
    client_resp = test_client.post("/api/clients", json={
        "name": "Req Client",
        "industry": "Tech"
    }, headers=auth_headers)
    client_id = client_resp.json()["id"]

    response = test_client.post(f"/api/clients/{client_id}/requirements", json={
        "title": "New Requirement",
        "description": "Details",
        "priority": "High"
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["title"] == "New Requirement"

def test_list_requirements(test_client, auth_headers):
    client_resp = test_client.post("/api/clients", json={
        "name": "Req List Client",
        "industry": "Tech"
    }, headers=auth_headers)
    client_id = client_resp.json()["id"]

    test_client.post(f"/api/clients/{client_id}/requirements", json={
        "title": "Req 1",
        "description": "Desc",
        "priority": "Low"
    }, headers=auth_headers)

    response = test_client.get(f"/api/clients/{client_id}/requirements", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_update_requirement_status(test_client, auth_headers):
    client_resp = test_client.post("/api/clients", json={
        "name": "Req Update Client",
        "industry": "Tech"
    }, headers=auth_headers)
    client_id = client_resp.json()["id"]

    req_resp = test_client.post(f"/api/clients/{client_id}/requirements", json={
        "title": "Req To Update",
        "description": "Desc",
        "priority": "Low"
    }, headers=auth_headers)
    req_id = req_resp.json()["id"]

    response = test_client.put(f"/api/clients/{client_id}/requirements/{req_id}/status", json={
        "status": "In Progress"
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["status"] == "In Progress"
