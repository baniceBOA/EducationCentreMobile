import pytest
from app.viewmodels.lesson_runner_vm import LessonRunnerViewModel
from app.models.module import Module
from unittest.mock import MagicMock

@pytest.fixture
def sample_module():
    return Module.from_json({
        "id": 1,
        "title": "Algebra",
        "steps": []
    })

@pytest.fixture
def mock_api_client():
    client = MagicMock()
    client.fetch_steps.return_value = [
        MagicMock(id=10, type="text", content="Step 1", is_correct=lambda x: True),
        MagicMock(id=11, type="quiz", question="Step 2", is_correct=lambda x: x == "4")
    ]
    client.fetch_module_progress.return_value = {
        "completed_step_ids": []
    }
    client.submit_step.return_value = {"status": "success"}
    return client

def test_steps_loaded_from_api(sample_module, mock_api_client):
    runner = LessonRunnerViewModel(module=sample_module, api_client=mock_api_client)
    
    assert len(runner.steps) == 2
    assert runner.current_step.id == 10
    assert runner.can_move_next is True
    mock_api_client.fetch_steps.assert_called_once_with(1)

def test_navigation_logic(sample_module, mock_api_client):
    runner = LessonRunnerViewModel(module=sample_module, api_client=mock_api_client)
    
    # Starts at first step
    assert runner.current_step.id == 10
    assert runner.can_move_next is True
    
    # Move to next
    runner.next_step()
    assert runner.current_step.id == 11
    assert runner.is_last_step is True

def test_progress_calculation(sample_module, mock_api_client):
    runner = LessonRunnerViewModel(module=sample_module, api_client=mock_api_client)
    assert runner.progress == 0.0
    runner.next_step()
    assert runner.progress == 0.5  # One out of two steps done

def test_validate_answer_submits_to_api(sample_module, mock_api_client):
    runner = LessonRunnerViewModel(module=sample_module, api_client=mock_api_client)
    
    # Move to quiz step
    runner.next_step()
    assert runner.current_step.id == 11
    
    result = runner.validate_answer("4")
    assert result is True
    assert runner.can_move_next is True
    mock_api_client.submit_step.assert_called_once_with(11, "4")

def test_resume_from_progress(sample_module, mock_api_client):
    mock_api_client.fetch_module_progress.return_value = {
        "completed_step_ids": [10]
    }
    runner = LessonRunnerViewModel(module=sample_module, api_client=mock_api_client)
    
    # Should resume at second step since first is completed
    assert runner.current_step.id == 11
    assert runner.index == 1

