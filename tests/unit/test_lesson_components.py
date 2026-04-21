import pytest
from kivymd.app import MDApp
import pytest
from app.views.lesson_screen import LessonScreen
from app.models.step import Step

@pytest.fixture(autouse=True)
def mock_app():
    app = MDApp()
    app.theme_cls.primary_palette = "Indigo"
    # This registers the app globally for KivyMD widgets to find
    return app


def test_component_selection_logic(mock_app):
    # Now widgets won't crash looking for theme_cls
    """Verify the screen selects the right UI factory based on step type."""
    screen = LessonScreen()
    
    text_step = Step(step_id=1, step_type="text", content="Hello World")
    quiz_step = Step(step_id=2, step_type="quiz", question="2+2?")
    
    assert screen.get_component_for_step(text_step).__class__.__name__ == "StepTextContent"
    assert screen.get_component_for_step(quiz_step).__class__.__name__ == "StepQuizContent"






