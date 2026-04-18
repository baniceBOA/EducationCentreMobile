import pytest
from app.services.storage_service import StorageService

def test_storage_consistency():
    """Verify that data saved can be retrieved, regardless of platform."""
    StorageService.save("test_key", "secure_value_123")
    
    value = StorageService.get("test_key")
    assert value == "secure_value_123"

def test_clear_storage():
    StorageService.save("temp", "data")
    StorageService.clear("temp")
    assert StorageService.get("temp") is None