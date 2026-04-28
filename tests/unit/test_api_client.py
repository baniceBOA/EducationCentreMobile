import pytest
from app.services.api_client import ApiClient
from app.config import settings

@pytest.fixture
def client():
    return ApiClient()

def test_client_uses_correct_url(monkeypatch):
    monkeypatch.setattr("app.config.settings.API_BASE_URL", "http://test-server/api/mobile")
    
    from app.services.api_client import ApiClient
    client = ApiClient()
    
    assert client.base_url == "http://test-server/api/mobile"


def test_fetch_courses_success(client, mock_api):
    """Verify fetch_courses returns list of courses."""
    courses = client.fetch_courses()
    
    assert courses is not None
    assert len(courses) == 2
    assert courses[0]["title"] == "Introduction to Algebra"
    assert mock_api.called


def test_fetch_modules_success(client, mock_api):
    """Verify fetch_modules returns modules for a course."""
    modules = client.fetch_modules(1)
    
    assert modules is not None
    assert len(modules) == 1
    assert modules[0]["title"] == "Introduction to Algebra"


def test_fetch_steps_success(client, mock_api):
    """Verify fetch_steps returns Step objects."""
    steps = client.fetch_steps(1)
    
    assert steps is not None
    assert len(steps) == 3
    assert steps[0].id == 101
    assert steps[0].type == "text"


def test_fetch_module_progress_success(client, mock_api):
    """Verify fetch_module_progress returns progress data."""
    progress = client.fetch_module_progress(1)
    
    assert progress is not None
    assert progress["module_id"] == 1
    assert progress["completed_step_ids"] == []


def test_submit_step_success(client, mock_api):
    """Verify submit_step returns submission result."""
    result = client.submit_step(101, "test answer")
    
    assert result is not None
    assert result["status"] == "success"


def test_fetch_courses_404_returns_none(client, mock_api):
    """Ensure 404 returns None instead of crashing."""
    mock_api.get(f"{settings.API_BASE_URL}/courses", status_code=404)
    
    result = client.fetch_courses()
    assert result is None


def test_fetch_steps_404_returns_none(client, mock_api):
    """Ensure 404 returns None for steps."""
    mock_api.get(f"{settings.API_BASE_URL}/modules/999/steps", status_code=404)
    
    result = client.fetch_steps(999)
    assert result is None


def test_fetch_courses_malformed_json(client, mock_api):
    """Ensure the client handles invalid JSON text gracefully."""
    mock_api.get(f"{settings.API_BASE_URL}/courses", text="invalid{json:", status_code=200)
    
    result = client.fetch_courses()
    assert result is None


def test_fetch_courses_server_error(client, mock_api):
    """Ensure 500 errors are caught."""
    mock_api.get(f"{settings.API_BASE_URL}/courses", status_code=500)
    
    result = client.fetch_courses()
    assert result is None

