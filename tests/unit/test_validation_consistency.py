import pytest
from app.models.step import Step
from app.services.grading_service import GradingService

def test_quiz_validation_matches_backend():
    """
    Ensures quiz validation is case-insensitive and whitespace-resilient, 
    matching the GradeService logic in the web version.
    """
    step_data = {
        "id": 1,
        "type": "quiz",
        "correct_answer": "Nairobi"
    }
    step = Step.from_json(step_data)
    
    # Exact match
    assert GradingService.check_answer(step, "Nairobi") is True
    # Case insensitivity check (Common on mobile keyboards)
    assert GradingService.check_answer(step, "nairobi") is True
    # Whitespace check (Common with mobile auto-complete)
    assert GradingService.check_answer(step, " Nairobi ") is True
    # Incorrect answer
    assert GradingService.check_answer(step, "Mombasa") is False

def test_slider_threshold_matches_backend():
    """
    Ensures slider validation handles the 'threshold' logic 
    defined in the web GradeService.
    """
    step_data = {
        "id": 2,
        "type": "slider",
        "target_value": 80,
        "threshold": 2
    }
    step = Step.from_json(step_data)
    
    # Edge of threshold (upper)
    assert GradingService.validate_slider(step, 82.0) is True
    # Edge of threshold (lower)
    assert GradingService.validate_slider(step, 78.0) is True
    # Floating point precision (common in KivyMD MDSlider)
    assert GradingService.validate_slider(step, 79.9999) is True
    # Outside threshold
    assert GradingService.validate_slider(step, 77.9) is False
    assert GradingService.validate_slider(step, 82.1) is False

def test_empty_input_handling():
    """Ensures the app doesn't crash on null or empty inputs."""
    step = Step.from_json({"id": 3, "type": "quiz", "correct_answer": "42"})
    
    assert GradingService.check_answer(step, "") is False
    assert GradingService.check_answer(step, None) is False

def test_malformed_numeric_input():
    """Ensures slider validation handles non-numeric strings safely."""
    step = Step.from_json({"id": 4, "type": "slider", "target_value": 50, "threshold": 5})
    
    # If the UI somehow passes a string to the slider validator
    assert GradingService.validate_slider(step, "not-a-number") is False