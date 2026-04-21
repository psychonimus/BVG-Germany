"""Backend API tests for BVG Germany"""
import os
import pytest
import requests

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'https://global-workforce-hub.preview.emergentagent.com').rstrip('/')
API = f"{BASE_URL}/api"


@pytest.fixture(scope="module")
def client():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


# ============ Root ============
class TestRoot:
    def test_root(self, client):
        r = client.get(f"{API}/")
        assert r.status_code == 200
        data = r.json()
        assert "message" in data and "status" in data
        assert data["status"] == "online"


# ============ Employer Enquiries ============
class TestEmployerEnquiries:
    def test_create_employer_valid(self, client):
        payload = {
            "company_name": "TEST_ACME GmbH",
            "contact_person": "Hans Mueller",
            "email": "test_hans@acme.de",
            "roles_needed": "Nurses",
            "phone": "+49123456789",
            "headcount": "10",
            "message": "Need nurses urgently"
        }
        r = client.post(f"{API}/enquiries/employer", json=payload)
        assert r.status_code == 200, r.text
        data = r.json()
        assert "id" in data and "created_at" in data
        assert data["company_name"] == payload["company_name"]
        assert "_id" not in data
        pytest.employer_id = data["id"]

    def test_create_employer_invalid_email(self, client):
        r = client.post(f"{API}/enquiries/employer", json={
            "company_name": "X", "contact_person": "Y",
            "email": "not-an-email", "roles_needed": "Dev"
        })
        assert r.status_code == 422

    def test_create_employer_missing_fields(self, client):
        r = client.post(f"{API}/enquiries/employer", json={"company_name": "X"})
        assert r.status_code == 422

    def test_list_employer_no_id_leak(self, client):
        r = client.get(f"{API}/enquiries/employer")
        assert r.status_code == 200
        rows = r.json()
        assert isinstance(rows, list)
        for row in rows:
            assert "_id" not in row
            assert "id" in row
        # Verify created record is present
        assert any(row["company_name"] == "TEST_ACME GmbH" for row in rows)


# ============ Candidate Applications ============
class TestCandidateApplications:
    def test_create_candidate_valid(self, client):
        payload = {
            "full_name": "TEST_Priya Sharma",
            "email": "test_priya@example.com",
            "profession": "Registered Nurse",
            "phone": "+911234567890",
            "experience_years": "5",
            "german_language_level": "B1",
            "message": "Looking forward"
        }
        r = client.post(f"{API}/applications/candidate", json=payload)
        assert r.status_code == 200, r.text
        data = r.json()
        assert "id" in data and "created_at" in data
        assert data["full_name"] == payload["full_name"]
        assert "_id" not in data

    def test_create_candidate_invalid_email(self, client):
        r = client.post(f"{API}/applications/candidate", json={
            "full_name": "Y", "email": "not-an-email", "profession": "Dev"
        })
        assert r.status_code == 422

    def test_create_candidate_missing_fields(self, client):
        r = client.post(f"{API}/applications/candidate", json={"full_name": "X"})
        assert r.status_code == 422

    def test_list_candidate_no_id_leak(self, client):
        r = client.get(f"{API}/applications/candidate")
        assert r.status_code == 200
        rows = r.json()
        for row in rows:
            assert "_id" not in row
            assert "id" in row
        assert any(row["full_name"] == "TEST_Priya Sharma" for row in rows)


# ============ Stats ============
class TestStats:
    def test_stats_counts_increase(self, client):
        before = client.get(f"{API}/stats").json()
        assert "employer_enquiries" in before and "candidate_applications" in before

        client.post(f"{API}/enquiries/employer", json={
            "company_name": "TEST_StatsCo", "contact_person": "T",
            "email": "test_stats@co.de", "roles_needed": "QA"
        })
        client.post(f"{API}/applications/candidate", json={
            "full_name": "TEST_Stats Candidate",
            "email": "test_statscand@example.com", "profession": "QA"
        })

        after = client.get(f"{API}/stats").json()
        assert after["employer_enquiries"] >= before["employer_enquiries"] + 1
        assert after["candidate_applications"] >= before["candidate_applications"] + 1
