import io

def test_upload_excel_valid(test_client, auth_headers):
    # Dummy client
    client_resp = test_client.post("/api/clients/", json={"name": "Ingest Client"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    file_content = b"dummy excel content"
    response = test_client.post(
        f"/api/ingestion/{client_id}/upload",
        files={"file": ("test.xlsx", io.BytesIO(file_content), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")},
        headers=auth_headers
    )
    assert response.status_code == 200

def test_upload_excel_invalid_format(test_client, auth_headers):
    client_resp = test_client.post("/api/clients/", json={"name": "Ingest Client 2"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    file_content = b"invalid format"
    response = test_client.post(
        f"/api/ingestion/{client_id}/upload",
        files={"file": ("test.txt", io.BytesIO(file_content), "text/plain")},
        headers=auth_headers
    )
    assert response.status_code == 400

def test_upload_csv_valid(test_client, auth_headers):
    client_resp = test_client.post("/api/clients/", json={"name": "Ingest Client 3"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    file_content = b"id,amount,date\n1,100,2023-01-01"
    response = test_client.post(
        f"/api/ingestion/{client_id}/upload",
        files={"file": ("test.csv", io.BytesIO(file_content), "text/csv")},
        headers=auth_headers
    )
    assert response.status_code == 200

def test_upload_empty_file(test_client, auth_headers):
    client_resp = test_client.post("/api/clients/", json={"name": "Ingest Client 4"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    file_content = b""
    response = test_client.post(
        f"/api/ingestion/{client_id}/upload",
        files={"file": ("empty.csv", io.BytesIO(file_content), "text/csv")},
        headers=auth_headers
    )
    assert response.status_code == 400

def test_upload_missing_columns(test_client, auth_headers):
    client_resp = test_client.post("/api/clients/", json={"name": "Ingest Client 5"}, headers=auth_headers)
    client_id = client_resp.json()["id"]

    file_content = b"wrong,cols\n1,2"
    response = test_client.post(
        f"/api/ingestion/{client_id}/upload",
        files={"file": ("wrong.csv", io.BytesIO(file_content), "text/csv")},
        headers=auth_headers
    )
    assert response.status_code == 400
