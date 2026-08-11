def test_run_reconciliation(test_client, auth_headers):
    client_resp = test_client.post("/api/clients/", json={"name": "Recon Client"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    response = test_client.post(f"/api/reconciliation/{client_id}/run", headers=auth_headers)
    assert response.status_code == 200
    assert "run_id" in response.json()

def test_exact_match(test_client, auth_headers):
    # Setup test data with exact match
    pass

def test_amount_mismatch(test_client, auth_headers):
    pass

def test_missing_transaction(test_client, auth_headers):
    pass

def test_duplicate_detection(test_client, auth_headers):
    pass

def test_tolerance_matching(test_client, auth_headers):
    pass
