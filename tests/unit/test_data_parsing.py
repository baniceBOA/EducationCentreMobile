import pytest
from app.models.module import Module
from app.models.step import Step

def test_parse_module_json():
    """Verify that a Module object is correctly instantiated from JSON."""
    raw_json = {
        "id": 1,
        "title": "Algebra Basics",
        "steps": [
            {"id": 10, "type": "text", "content": "Welcome"},
            {"id": 11, "type": "quiz", "question": "2+2?", "correct_answer": "4"}
        ]
    }
    
    module = Module.from_json(raw_json)
    
    assert module.id == 1
    assert module.title == "Algebra Basics"
    assert len(module.steps) == 2
    assert isinstance(module.steps[0], Step)
    assert module.steps[1].type == "quiz"

def test_parse_step_quiz_logic():
    """Verify Step logic for quiz types."""
    quiz_json = {
        "id": 20,
        "type": "quiz",
        "question": "What is x if 2x=10?",
        "correct_answer": "5"
    }
    
    step = Step.from_json(quiz_json)
    
    assert step.type == "quiz"
    assert step.question == "What is x if 2x=10?"
    # The 'Data Processor' logic check
    assert step.check_answer("5") is True
    assert step.check_answer("10") is False

def test_parse_step_slider_logic():
    """Verify Step logic for slider types with thresholds."""
    slider_json = {
        "id": 21,
        "type": "slider",
        "target_value": 80,
        "threshold": 5
    }
    
    step = Step.from_json(slider_json)
    
    # Test grading logic inside the model
    assert step.check_answer(82) is True  # Within threshold
    assert step.check_answer(74) is False # Outside threshold