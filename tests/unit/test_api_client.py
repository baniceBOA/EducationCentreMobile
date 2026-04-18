import pytest
from app.services.api_client import ApiClient
# tests/unit/test_api_client.py
from app.config import settings

def test_client_uses_correct_url():
    # Force a specific URL for this test
    settings.API_BASE_URL = "http://test-server/api"
    
    from app.services.api_client import ApiClient
    client = ApiClient()
    
    assert client.base_url == "http://test-server/api"

def test_fetch_modules_success(mock_api):
    # Setup
    client = ApiClient(base_url="http://127.0.0.1:5000/api")
    
    # Execute
    modules = client.get_all_modules()
    
    # Assert
    assert len(modules) == 2
    assert modules[0]["title"] == "Introduction to Algebra"
    assert mock_api.called
    assert mock_api.call_count == 1

def test_login_persistence(mock_api):
    client = ApiClient(base_url="http://127.0.0.1:5000/api")
    
    response = client.login("test@example.com", "password123")
    
    assert response["status"] == "success"
    assert client.token == "mock-jwt-token-123"

import pytest
from app.services.api_client import ApiClient
from app.config import settings

@pytest.fixture
def client():
    return ApiClient()

def test_fetch_module_404_handling(client, mock_api):
    """Ensure 404 returns None instead of crashing."""
    mock_api.get(f"{settings.API_BASE_URL}/modules/999", status_code=404)
    
    result = client.get_module(999)
    assert result is None

def test_fetch_module_malformed_json(client, mock_api):
    """Ensure the client handles invalid JSON text gracefully."""
    mock_api.get(f"{settings.API_BASE_URL}/modules/1", text="invalid{json:", status_code=200)
    
    result = client.get_module(1)
    assert result is None

def test_fetch_module_server_error(client, mock_api):
    """Ensure 500 errors are caught."""
    mock_api.get(f"{settings.API_BASE_URL}/modules/1", status_code=500)
    
    result = client.get_module(1)
    assert result is None