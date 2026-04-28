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
        m.post("http://127.0.0.1:5000/api/mobile/login", json={
            "status": "success",
            "user": {"email": "test@example.com"}
        }, status_code=200)

        # Mock Signup Success
        m.post("http://127.0.0.1:5000/api/mobile/signup", json={
            "status": "success",
            "message": "User created"
        }, status_code=201)

        # Mock Courses List
        m.get("http://127.0.0.1:5000/api/mobile/courses", json=[
            {"id": 1, "title": "Introduction to Algebra", "step_count": 5},
            {"id": 2, "title": "Linear Equations", "step_count": 8}
        ], status_code=200)

        # Mock Course Modules
        m.get("http://127.0.0.1:5000/api/mobile/courses/1/modules", json=[
            {"id": 1, "title": "Introduction to Algebra", "step_count": 5}
        ], status_code=200)

        # Mock Module Steps
        m.get("http://127.0.0.1:5000/api/mobile/modules/1/steps", json=[
            {"id": 101, "type": "text", "content": "Welcome to Algebra!"},
            {"id": 102, "type": "quiz", "question": "What is 2x = 4?", "correct_answer": "2"},
            {"id": 103, "type": "slider", "target_value": 75, "threshold": 5}
        ], status_code=200)

        # Mock Module Progress
        m.get("http://127.0.0.1:5000/api/mobile/modules/1/progress", json={
            "module_id": 1,
            "completed_step_ids": []
        }, status_code=200)

        # Mock Step Submission
        m.post("http://127.0.0.1:5000/api/mobile/steps/101/submit", json={
            "status": "success",
            "correct": True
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

