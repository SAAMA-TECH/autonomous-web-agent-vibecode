import pytest
from fastapi.testclient import TestClient
from backend.integration.main import app

client = TestClient(app)


def test_health_check_endpoint() -> None:
    """Verify GET /api/v1/health returns 200 OK and expected services."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "database" in data["services"]


def test_plan_endpoint_success() -> None:
    """Verify POST /api/v1/plan successfully compiles goals and steps."""
    payload = {"query": "Find scholarships for engineering students", "max_steps": 3}
    response = client.post("/api/v1/plan", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "goal_id" in data
    assert data["structured_goal"]["objective"] == "Find scholarships for engineering students"
    assert len(data["steps"]) <= 3


def test_plan_endpoint_empty_query() -> None:
    """Verify POST /api/v1/plan rejects blank queries with 400 Bad Request."""
    response = client.post("/api/v1/plan", json={"query": "   "})
    assert response.status_code == 400


def test_browse_endpoint() -> None:
    """Verify POST /api/v1/browse executes single step."""
    payload = {
        "goal_id": "goal_test_browse",
        "step": {
            "step_id": 1,
            "action": "navigate",
            "url": "https://example.com",
            "description": "Navigate to example page",
        },
    }
    response = client.post("/api/v1/browse", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["step_id"] == 1
    assert data["status"] == "success"


def test_process_endpoint() -> None:
    """Verify POST /api/v1/process cleans DOM and extracts entities."""
    payload = {
        "goal_id": "goal_test_process",
        "step_id": 1,
        "raw_html": "<html><body><h1>Test Header</h1><p>Price: $149.99</p></body></html>",
        "source_domain": "example.com",
        "extraction_keys": ["price"],
    }
    response = client.post("/api/v1/process", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["step_id"] == 1
    assert data["source_domain"] == "example.com"
    assert "Test Header" in data["cleaned_markdown"]
    assert data["entities"].get("price") == "$149.99"


def test_verify_endpoint() -> None:
    """Verify POST /api/v1/verify calculates confidence score and compiles FinalReport."""
    payload = {
        "goal_id": "goal_test_verify",
        "extracted_data": [
            {
                "source": "amazon.com",
                "entities": {"price": "$149.99", "availability": "In Stock"},
            },
            {
                "source": "bestbuy.com",
                "entities": {"price": "$149.99", "availability": "In Stock"},
            },
        ],
    }
    response = client.post("/api/v1/verify", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["goal_id"] == "goal_test_verify"
    assert data["confidence_score"] == 1.0
    assert len(data["comparison_table"]) == 2
    assert len(data["sources"]) == 2


def test_execute_mission_endpoint() -> None:
    """Verify POST /api/v1/execute executes the complete end-to-end mission loop."""
    payload = {
        "query": "Compare prices of Kindle on Amazon vs Best Buy",
        "max_steps": 2,
    }
    response = client.post("/api/v1/execute", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "goal_id" in data
    assert "summary" in data
    assert data["confidence_score"] > 0.0
    assert len(data["comparison_table"]) > 0


def test_sessions_listing_and_detail_endpoint() -> None:
    """Verify GET /api/v1/sessions and GET /api/v1/sessions/{goal_id}."""
    # First create a session by planning
    plan_res = client.post("/api/v1/plan", json={"query": "Track session query"})
    assert plan_res.status_code == 200
    goal_id = plan_res.json()["goal_id"]

    # List sessions
    list_res = client.get("/api/v1/sessions")
    assert list_res.status_code == 200
    sessions = list_res.json()
    assert any(s["goal_id"] == goal_id for s in sessions)

    # Get session details
    detail_res = client.get(f"/api/v1/sessions/{goal_id}")
    assert detail_res.status_code == 200
    detail = detail_res.json()
    assert detail["session"]["goal_id"] == goal_id
    assert len(detail["steps"]) > 0
