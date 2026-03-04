from fastapi.testclient import TestClient
from src.main import app
import pytest

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_analyze_resume_no_pdf():
    files = {"file": ("test.txt", b"dummy content", "text/plain")}
    response = client.post("/analyze", files=files)
    assert response.status_code == 400
    assert "Only PDF files are supported" in response.json()["detail"]
