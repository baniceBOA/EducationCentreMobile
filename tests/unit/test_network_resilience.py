import pytest
import os
from app.viewmodels.dashboard_vm import DashboardViewModel


def test_retry_logic_flow(mock_api, client):
    # Clear stale cache before test
    if os.path.exists("module_cache.json"):
        os.remove("module_cache.json")
    vm = DashboardViewModel(api_client=client)
    
    # 1. Simulate a failed connection (Timeout or 500)
    mock_api.get("http://127.0.0.1:5000/api/mobile/courses", status_code=500)
    vm.load_modules()
    
    assert vm.error_message == "Network error. Check your connection."
    assert vm.show_retry is True
    
    # 2. Fix the connection in the mock
    mock_api.get("http://127.0.0.1:5000/api/mobile/courses", json=[{"id": 1, "title": "Recovered"}], status_code=200)
    
    # 3. Trigger Retry
    vm.load_modules()
    
    assert vm.error_message == ""
    assert len(vm.modules) == 1
    assert vm.show_retry is False

