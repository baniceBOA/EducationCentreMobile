import pytest
import os
import requests
from app.viewmodels.dashboard_vm import DashboardViewModel


def test_offline_fallback_logic(mock_api, client, tmp_path):
    """Verify that failing network triggers cached data retrieval."""
    # Clear stale cache before test
    if os.path.exists("module_cache.json"):
        os.remove("module_cache.json")
    vm = DashboardViewModel(api_client=client)
    
    # 1. Pre-populate cache with mock data
    cached_data = [{"id": 1, "title": "Cached Algebra"}]
    vm.cache_service.save_to_disk(cached_data)
    
    # 2. Simulate complete network failure (No internet)
    mock_api.get("http://127.0.0.1:5000/api/mobile/courses", exc=requests.exceptions.ConnectionError("Connection Refused"))
    
    vm.load_modules()
    
    # 3. Assertions
    assert vm.is_offline is True
    assert len(vm.modules) == 1
    assert vm.modules[0]["title"] == "Cached Algebra"
    assert "Viewing offline" in vm.status_message

