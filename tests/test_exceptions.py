def test_list_exceptions(test_client, auth_headers):
    client_resp = test_client.post("/api/clients/", json={"name": "Exc Client"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    response = test_client.get(f"/api/exceptions/{client_id}", headers=auth_headers)
    assert response.status_code == 200

def test_resolve_exception(test_client, auth_headers):
    # Assume exception exists
    pass

def test_escalate_exception(test_client, auth_headers):
    pass

def test_add_comment(test_client, auth_headers):
    pass
