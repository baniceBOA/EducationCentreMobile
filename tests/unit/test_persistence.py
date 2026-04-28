import pytest
from unittest.mock import MagicMock
from app.viewmodels.lesson_runner_vm import LessonRunnerViewModel
from app.models.module import Module
from app.services.persistence_service import PersistenceService

@pytest.fixture
def sample_module():
    return Module.from_json({
        "id": 105,
        "title": "Test Module",
        "steps": []
    })

@pytest.fixture
def mock_api_client():
    client = MagicMock()
    client.fetch_steps.return_value = [
        MagicMock(id=1, type="text", is_correct=lambda x: True),
        MagicMock(id=2, type="text", is_correct=lambda x: True),
        MagicMock(id=3, type="text", is_correct=lambda x: True)
    ]
    client.fetch_module_progress.return_value = {"completed_step_ids": []}
    return client

def test_save_and_resume_progress(sample_module, mock_api_client):
    """Verify that current index is saved and reloaded."""
    # 1. Simulate user moving to the second step (index 1)
    runner = LessonRunnerViewModel(module=sample_module, api_client=mock_api_client)
    runner.next_step() 
    
    # 2. Save the state
    PersistenceService.save_progress(module_id=105, step_index=1)
    
    # 3. Simulate app restart and check the stored value
    saved_index = PersistenceService.get_last_step(module_id=105)
    assert saved_index == 1

def test_resume_from_viewmodel(sample_module, mock_api_client):
    """Verify ViewModel initializes at the saved index."""
    PersistenceService.save_progress(module_id=105, step_index=2)
    
    runner = LessonRunnerViewModel(module=sample_module, api_client=mock_api_client)
    # The runner should check persistence upon init
    assert runner.index == 2
    assert runner.current_step.id == 3
