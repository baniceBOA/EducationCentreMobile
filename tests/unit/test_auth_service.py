import pytest
from app.services.auth_service import AuthService
from app.config import settings

@pytest.fixture
def auth_service():
    """Returns an instance of AuthService configured for testing."""
    return AuthService()

def test_login_success(auth_service, mock_api):
    """Test that valid credentials return success and store user."""
    email = "test@example.com"
    password = "password123"
    
    result = auth_service.login(email, password)
    
    assert result is not False
    assert auth_service.current_user["email"] == email
    assert auth_service.is_authenticated() is True

def test_login_failure_invalid_credentials(auth_service, mock_api):
    """Test that a 401 response results in a False return and no user."""
    mock_api.post(f"{settings.API_BASE_URL}/login", status_code=401)
    
    result = auth_service.login("wrong@email.com", "wrongpass")
    
    assert result is False
    assert auth_service.current_user is None
    assert auth_service.is_authenticated() is False

def test_signup_success(auth_service, mock_api):
    """Test that signing up correctly hits the API and returns success."""
    mock_api.post(f"{settings.API_BASE_URL}/signup", json={
        "status": "success",
        "message": "User created"
    }, status_code=201)
    
    result = auth_service.signup("newuser@example.com", "newpass123")
    
    assert result is True
    assert auth_service.current_user["email"] == "newuser@example.com"

def test_signup_failure_user_exists(auth_service, mock_api):
    """Test signup failure when email is already taken."""
    mock_api.post(f"{settings.API_BASE_URL}/signup", json={
        "status": "error",
        "message": "Email already exists"
    }, status_code=400)
    
    result = auth_service.signup("existing@example.com", "pass")
    
    assert result is False

def test_user_persistence(auth_service, mock_api):
    """Test that the user is saved and can be retrieved after restart."""
    auth_service.login("test@example.com", "password123")
    
    # Simulate app restart by creating a new service instance
    new_service = AuthService()
    
    assert new_service.current_user["email"] == "test@example.com"
    assert new_service.is_authenticated() is True

def test_logout_clears_persistence(auth_service, mock_api):
    """Test that logout wipes the user from disk."""
    auth_service.login("test@example.com", "password123")
    auth_service.logout()
    
    assert auth_service.current_user is None
    assert auth_service.is_authenticated() is False
    
    # Verify disk is empty
    new_service = AuthService()
    assert new_service.current_user is None
    assert new_service.is_authenticated() is False

