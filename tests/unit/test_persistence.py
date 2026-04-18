import pytest
from app.viewmodels.lesson_runner_vm import LessonRunnerViewModel
from app.models.module import Module
from app.services.persistence_service import PersistenceService

@pytest.fixture
def sample_module():
    return Module.from_json({
        "id": 105,
        "steps": [{"id": 1}, {"id": 2}, {"id": 3}]
    })

def test_save_and_resume_progress(sample_module):
    """Verify that current index is saved and reloaded."""
    # 1. Simulate user moving to the second step (index 1)
    runner = LessonRunnerViewModel(module=sample_module)
    runner.next_step() 
    
    # 2. Save the state
    PersistenceService.save_progress(module_id=105, step_index=1)
    
    # 3. Simulate app restart and check the stored value
    saved_index = PersistenceService.get_last_step(module_id=105)
    assert saved_index == 1

def test_resume_from_viewmodel(sample_module):
    """Verify ViewModel initializes at the saved index."""
    PersistenceService.save_progress(module_id=105, step_index=2)
    
    runner = LessonRunnerViewModel(module=sample_module)
    # The runner should check persistence upon init
    assert runner.index == 2
    assert runner.current_step.id == 3