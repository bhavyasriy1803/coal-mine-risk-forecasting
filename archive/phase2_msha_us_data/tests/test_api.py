"""
Coal Mine Safety Risk Forecasting System
Unit Tests — API Endpoints
"""

import pytest
import os
import sys
import json

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Test the health check endpoint."""

    def test_health_check(self):
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "models_loaded" in data
        assert "database" in data


class TestDashboardEndpoint:
    """Test dashboard summary endpoint."""

    def test_dashboard_summary(self):
        response = client.get("/api/dashboard/summary")
        assert response.status_code == 200
        data = response.json()
        assert "summary" in data
        assert "risk_distribution" in data
        assert "yearly_trends" in data
        assert "top_states" in data

    def test_summary_has_totals(self):
        response = client.get("/api/dashboard/summary")
        data = response.json()
        summary = data["summary"]
        assert summary["total_mines"] > 0
        assert summary["total_records"] > 0


class TestMinesEndpoint:
    """Test mine listing and detail endpoints."""

    def test_list_mines(self):
        response = client.get("/api/mines")
        assert response.status_code == 200
        data = response.json()
        assert "mines" in data
        assert "total" in data
        assert isinstance(data["mines"], list)

    def test_list_mines_pagination(self):
        response = client.get("/api/mines?page=1&limit=10")
        assert response.status_code == 200
        data = response.json()
        assert len(data["mines"]) <= 10

    def test_list_mines_search(self):
        response = client.get("/api/mines?search=mine")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data["mines"], list)

    def test_mine_not_found(self):
        response = client.get("/api/mines/9999999")
        assert response.status_code == 404


class TestTrendsEndpoint:
    """Test trend analysis endpoints."""

    def test_yearly_trends(self):
        response = client.get("/api/trends/yearly")
        assert response.status_code == 200
        data = response.json()
        assert "trends" in data
        assert len(data["trends"]) > 0

    def test_trends_have_required_fields(self):
        response = client.get("/api/trends/yearly")
        data = response.json()
        trend = data["trends"][0]
        assert "cal_yr" in trend
        assert "total_accidents" in trend


class TestHazardEndpoints:
    """Test hazard analysis endpoints."""

    def test_hazard_breakdown(self):
        response = client.get("/api/hazards")
        assert response.status_code == 200
        data = response.json()
        assert "hazards" in data
        assert "total" in data

    def test_hazard_trends(self):
        response = client.get("/api/hazards/trends")
        assert response.status_code == 200
        data = response.json()
        assert "trends" in data


class TestModelEndpoints:
    """Test model-related endpoints."""

    def test_available_models(self):
        response = client.get("/api/models/available")
        assert response.status_code == 200
        data = response.json()
        assert "models" in data
        assert isinstance(data["models"], list)
        # Models are loaded from .pkl files which may not exist in CI/test
        if len(data["models"]) > 0:
            assert "random_forest" in data["models"]

    def test_model_performance(self):
        response = client.get("/api/models/performance")
        assert response.status_code == 200
        data = response.json()
        assert "models" in data


class TestFilterEndpoints:
    """Test filter option endpoints."""

    def test_filters(self):
        response = client.get("/api/filters")
        assert response.status_code == 200
        data = response.json()
        assert "states" in data
        assert "years" in data
        assert isinstance(data["states"], list)
