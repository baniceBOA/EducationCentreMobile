import pytest
import requests_mock
from app.models.module import Module
from app.models.step import Step

@pytest.fixture
def mock_api():
    """
    Fixture to intercept HTTP requests and return mock data.
    Usage: def test_something(mock_api): ...
    """
    with requests_mock.Mocker() as m:
        # Mock Login Success
        m.post("http://127.0.0.1:5000/api/login", json={
            "status": "success",
            "token": "mock-jwt-token-123",
            "user": {"email": "test@example.com"}
        }, status_code=200)

        # Mock Module List
        m.get("http://127.0.0.1:5000/api/modules", json=[
            {"id": 1, "title": "Introduction to Algebra", "step_count": 5},
            {"id": 2, "title": "Linear Equations", "step_count": 8}
        ], status_code=200)

        # Mock Specific Module Detail (with steps)
        m.get("http://127.0.0.1:5000/api/modules/1", json={
            "id": 1,
            "title": "Introduction to Algebra",
            "steps": [
                {"id": 101, "type": "text", "content": "Welcome to Algebra!"},
                {"id": 102, "type": "quiz", "question": "What is 2x = 4?", "correct_answer": "2"},
                {"id": 103, "type": "slider", "target_value": 75, "threshold": 5}
            ]
        }, status_code=200)

        yield m

@pytest.fixture
def sample_module_data():
    """Provides a raw dictionary representing a module for unit testing models."""
    return {
        "id": 1,
        "title": "Test Module",
        "steps": [
            {"id": 101, "type": "text", "content": "Test Content"}
        ]
    }

@pytest.fixture
def sample_step_quiz():
    """Provides a Step object configured as a quiz."""
    return Step(content_json={
        "id": 102, 
        "type": "quiz", 
        "question": "What is 2+2?", 
        "correct_answer": "4"
    })

@pytest.fixture
def client():
    from app.services.api_client import ApiClient
    return ApiClient()


