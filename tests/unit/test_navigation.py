import pytest
from app.main import MainApp

@pytest.fixture
def app():
    app = MainApp()
    app.build()
    return app

def test_drawer_state_toggle(app):
    """Verify that the navigation drawer state can be toggled."""
    drawer = app.drawer
    
    # Initial state should be closed
    assert drawer.state == "close"
    
    # Toggle logic
    app.toggle_nav_drawer()
    assert drawer.state == "open"

