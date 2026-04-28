import pytest
from app.main import MainApp

@pytest.fixture
def app():
    return MainApp()

def test_screen_transition_login_to_dashboard(app):
    """Verify transition from login to dashboard."""
    app.build()  # Initialize the app and its screen manager
    sm = app.sm  # Access the screen manager
    sm.current = "login"
    
    # Simulate successful login navigation
    app.change_screen("dashboard")
    
    assert sm.current == "dashboard"
    # Verify transition type is appropriate for top-level
    assert sm.transition.direction == "left"

