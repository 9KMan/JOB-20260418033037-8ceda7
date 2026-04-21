# Unit Tests - Backend

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert data["version"] == "1.0.0"

def test_list_projects():
    response = client.get("/api/projects")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_team_metrics():
    response = client.get("/api/metrics/team")
    assert response.status_code == 200
    data = response.json()
    assert "total_projects" in data
    assert "code_quality_score" in data