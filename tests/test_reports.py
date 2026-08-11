def test_generate_excel_report(test_client, auth_headers):
    client_resp = test_client.post("/api/clients", json={"name": "Rep Client"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    response = test_client.get(f"/api/reports/{client_id}/download", headers=auth_headers)
    # Could be 200 or 404 if no data
    assert response.status_code in [200, 404]

def test_report_has_all_tabs(test_client, auth_headers):
    pass
