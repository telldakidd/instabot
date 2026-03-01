def test_generate_document(test_client, auth_headers):
    resp = test_client.post("/api/documents/generate", json={
        "doc_type": "proposal",
        "context": {"client_name": "Test Client", "client_company": "TestCo"},
    }, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["doc_type"] == "proposal"
    assert len(data["content"]) > 0


def test_generate_and_list_documents(test_client, auth_headers):
    test_client.post("/api/documents/generate", json={
        "doc_type": "sow",
        "context": {},
    }, headers=auth_headers)
    test_client.post("/api/documents/generate", json={
        "doc_type": "recap",
        "context": {},
    }, headers=auth_headers)

    resp = test_client.get("/api/documents", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.json()) == 2


def test_generate_requires_auth(test_client):
    resp = test_client.post("/api/documents/generate", json={
        "doc_type": "proposal", "context": {},
    })
    assert resp.status_code == 401
