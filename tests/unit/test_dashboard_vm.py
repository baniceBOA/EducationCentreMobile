import pytest
from app.viewmodels.dashboard_vm import DashboardViewModel
from app.services.api_client import ApiClient

@pytest.fixture
def dashboard_vm(mock_api):
    client = ApiClient()
    return DashboardViewModel(api_client=client)

def test_load_modules_success(dashboard_vm, mock_api):
    """Verify modules are correctly loaded into the ViewModel."""
    dashboard_vm.load_modules()
    
    assert len(dashboard_vm.modules) == 2
    assert dashboard_vm.modules[0].title == "Introduction to Algebra"
    assert dashboard_vm.is_loading is False

def test_load_modules_empty_state(dashboard_vm, mock_api):
    """Verify handling when the backend returns an empty list."""
    mock_api.get("http://127.0.0.1:5000/api/modules", json=[], status_code=200)
    
    dashboard_vm.load_modules()
    
    assert len(dashboard_vm.modules) == 0
    assert dashboard_vm.error_message == "No modules available yet."