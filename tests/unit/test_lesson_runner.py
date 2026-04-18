import pytest
from app.viewmodels.lesson_runner_vm import LessonRunnerViewModel
from app.models.module import Module

@pytest.fixture
def sample_module():
    return Module.from_json({
        "id": 1,
        "title": "Algebra",
        "steps": [
            {"id": 10, "type": "text", "content": "Step 1"},
            {"id": 11, "type": "quiz", "question": "Step 2", "correct_answer": "4"}
        ]
    })

def test_navigation_logic(sample_module):
    runner = LessonRunnerViewModel(module=sample_module)
    
    # Starts at first step
    assert runner.current_step.id == 10
    assert runner.can_move_next is True
    
    # Move to next
    runner.next_step()
    assert runner.current_step.id == 11
    assert runner.is_last_step is True

def test_progress_calculation(sample_module):
    runner = LessonRunnerViewModel(module=sample_module)
    assert runner.progress == 0.0
    runner.next_step()
    assert runner.progress == 0.5 # One out of two steps done