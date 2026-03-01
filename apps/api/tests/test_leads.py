def test_create_lead(test_client, auth_headers):
    resp = test_client.post("/api/leads", json={
        "name": "Jane Doe",
        "email": "jane@example.com",
        "company": "Acme Inc",
        "source": "instagram",
    }, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Jane Doe"
    assert data["status"] == "new"
    assert data["score"] == 0


def test_list_leads(test_client, auth_headers):
    test_client.post("/api/leads", json={
        "name": "Lead 1", "email": "l1@test.com",
    }, headers=auth_headers)
    test_client.post("/api/leads", json={
        "name": "Lead 2", "email": "l2@test.com",
    }, headers=auth_headers)
    resp = test_client.get("/api/leads", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.json()) == 2


def test_score_lead(test_client, auth_headers):
    resp = test_client.post("/api/leads", json={
        "name": "Scorer",
        "email": "scorer@test.com",
        "company": "ScorerCo",
        "source": "referral",
        "intake_answers": {
            "business_type": "Dental",
            "pain_points": "Slow response",
            "budget_range": "$5K-$10K",
            "timeline": "ASAP",
        },
    }, headers=auth_headers)
    lead_id = resp.json()["id"]

    resp = test_client.post(f"/api/leads/{lead_id}/score", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["score"] > 0


def test_convert_lead(test_client, auth_headers):
    resp = test_client.post("/api/leads", json={
        "name": "Converter",
        "email": "convert@test.com",
        "company": "ConvertCo",
    }, headers=auth_headers)
    lead_id = resp.json()["id"]

    resp = test_client.post(f"/api/leads/{lead_id}/convert", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert "client_id" in data
    assert "project_id" in data

    # Verify lead is now converted
    resp = test_client.get(f"/api/leads/{lead_id}", headers=auth_headers)
    assert resp.json()["status"] == "converted"


def test_convert_lead_twice(test_client, auth_headers):
    resp = test_client.post("/api/leads", json={
        "name": "Double", "email": "double@test.com",
    }, headers=auth_headers)
    lead_id = resp.json()["id"]
    test_client.post(f"/api/leads/{lead_id}/convert", headers=auth_headers)
    resp = test_client.post(f"/api/leads/{lead_id}/convert", headers=auth_headers)
    assert resp.status_code == 400


def test_public_intake(test_client):
    resp = test_client.post("/api/public/intake", json={
        "name": "Public Person",
        "email": "public@test.com",
        "company": "PubCo",
        "business_type": "Dental",
        "pain_points": "Slow booking",
        "budget_range": "$3K-$7K",
        "timeline": "This month",
    })
    assert resp.status_code == 201
    assert "lead_id" in resp.json()
