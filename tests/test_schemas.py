import pytest
from pydantic import ValidationError

from shared.schemas import BrowserAction, BrowserResult, GoalSchema, PlanStep


def test_goal_schema_validation() -> None:
    """Verify that GoalSchema parses correct input and catches validation errors."""
    valid_data = {
        "goal_id": "goal_123",
        "objective": "Test objective",
        "constraints": ["limit 1", "limit 2"],
        "metadata": {"key": "value"},
    }
    goal = GoalSchema(**valid_data)
    assert goal.goal_id == "goal_123"
    assert len(goal.constraints) == 2

    invalid_data = {
        "objective": "Missing goal_id",
    }
    with pytest.raises(ValidationError):
        GoalSchema(**invalid_data)


def test_plan_step_schema() -> None:
    """Verify that PlanStep correctly validates actions and fields."""
    step = PlanStep(
        step_id=1,
        action=BrowserAction.NAVIGATE,
        url="https://example.com",
        description="Navigate to test site",
    )
    assert step.action == BrowserAction.NAVIGATE
    assert step.url == "https://example.com"


def test_browser_result_schema() -> None:
    """Verify that BrowserResult holds raw HTML and execution outputs."""
    result = BrowserResult(
        step_id=1,
        status="success",
        final_url="https://example.com",
        raw_html="<html><body>Hello</body></html>",
    )
    assert result.status == "success"
    assert result.raw_html == "<html><body>Hello</body></html>"
