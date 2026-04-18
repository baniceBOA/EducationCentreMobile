import pytest
from app.main import MainApp

@pytest.fixture
def app():
    return MainApp()

def test_drawer_state_toggle(app):
    """Verify that the navigation drawer state can be toggled."""
    # Assuming we name our drawer 'nav_drawer' in the KV/Python setup
    drawer = app.root.ids.nav_drawer
    
    # Initial state should be closed
    assert drawer.state == "close"
    
    # Toggle logic
    app.toggle_nav_drawer()
    assert drawer.state == "open"