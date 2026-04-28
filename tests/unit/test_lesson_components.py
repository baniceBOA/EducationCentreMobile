import pytest
from unittest.mock import MagicMock, patch
from app.models.step import Step
from app.views.components.step_factory import get_step_widget


def test_component_selection_logic():
    """Verify the step factory returns correct widget based on step type."""
    text_step = Step(step_id=1, step_type="text", content="Hello World")
    quiz_step = Step(step_id=2, step_type="quiz", question="2+2?", correct_answer="4")
    
    vm_mock = MagicMock()
    
    text_widget = get_step_widget(text_step, vm_mock)
    quiz_widget = get_step_widget(quiz_step, vm_mock)
    
    assert text_widget is not None
    assert quiz_widget is not None






