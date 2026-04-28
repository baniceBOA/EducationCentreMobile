import pytest
from unittest.mock import MagicMock
from app.viewmodels.lesson_runner_vm import LessonRunnerViewModel
from app.models.module import Module

@pytest.fixture
def mock_api_client():
    client = MagicMock()
    client.fetch_steps.return_value = [
        MagicMock(id=1, type="text", is_correct=lambda x: True),
        MagicMock(id=2, type="text", is_correct=lambda x: True),
        MagicMock(id=3, type="text", is_correct=lambda x: True),
        MagicMock(id=4, type="text", is_correct=lambda x: True)
    ]
    client.fetch_module_progress.return_value = {"completed_step_ids": []}
    return client

@pytest.fixture
def runner(mock_api_client):
    module = Module.from_json({
        "id": 1,
        "title": "Test Module",
        "steps": []
    })
    return LessonRunnerViewModel(module=module, api_client=mock_api_client)

def test_progress_calculation(runner):
    # Initial state (Step 1 of 4)
    assert runner.progress == 0.0
    
    # Move to Step 2
    runner.next_step()
    assert runner.progress == 0.25
    
    # Move to Step 4 (Final step)
    runner.next_step()
    runner.next_step()
    assert runner.progress == 0.75
