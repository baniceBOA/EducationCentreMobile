import pytest
from app.services.grading_service import GradingService
from app.models.step import Step

def test_grade_quiz_correct():
    """Ported from web test_grade_quiz_correct"""
    step = Step(step_id=1, step_type="quiz", correct_answer="42")
    
    is_correct = GradingService.check_answer(step, "42")
    assert is_correct is True

def test_grade_quiz_incorrect():
    """Ported from web test_grade_quiz_incorrect"""
    step = Step(step_id=1, step_type="quiz", correct_answer="42")
    
    # Test case-insensitivity or whitespace if your web app supports it
    is_correct = GradingService.check_answer(step, " 42 ")
    assert is_correct is True
    
    is_correct = GradingService.check_answer(step, "100")
    assert is_correct is False

def test_slider_threshold_grading():
    """Ported from web test_slider_threshold_grading"""
    # Target 80, threshold 2 (accepts 78-82)
    step = Step(step_id=2, step_type="slider", target_value=80, threshold=2)
    
    assert GradingService.validate_slider(step, 79.5) is True
    assert GradingService.validate_slider(step, 70) is False