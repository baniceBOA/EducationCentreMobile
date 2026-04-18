import pytest
from kivymd.app import MDApp
from app.main import MainApp

@pytest.fixture
def app():
    app = MainApp()
    return app

def test_theme_initialization(app):
    """Verify the app starts with Material 3 and the correct primary palette."""
    assert app.theme_cls.material_style == "M3"
    assert app.theme_cls.primary_palette == "Indigo"
    # Ensure default theme is Light but supports switching
    assert app.theme_cls.theme_style == "Light"

def test_dynamic_color_logic(app):
    """Verify the theme can switch to Dark mode correctly."""
    app.theme_cls.theme_style = "Dark"
    assert app.theme_cls.theme_style == "Dark"