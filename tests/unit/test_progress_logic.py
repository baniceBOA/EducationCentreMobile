import pytest
from app.viewmodels.lesson_runner_vm import LessonRunnerViewModel
from app.models.module import Module

@pytest.fixture
def runner():
    module = Module.from_json({
        "id": 1,
        "steps": [{"id": 1}, {"id": 2}, {"id": 3}, {"id": 4}]
    })
    return LessonRunnerViewModel(module=module)

def test_progress_calculation(runner):
    # Initial state (Step 1 of 4)
    assert runner.progress == 0
    
    # Move to Step 2
    runner.next_step()
    assert runner.progress == 0.25
    
    # Move to Step 4 (Final step)
    runner.next_step()
    runner.next_step()
    assert runner.progress == 0.75
