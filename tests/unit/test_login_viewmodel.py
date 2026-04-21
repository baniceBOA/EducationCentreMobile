import pytest
from app.viewmodels.login_vm import LoginViewModel

def test_login_validation_logic():
    vm = LoginViewModel(auth_service=None)
    
    # Test empty fields
    vm.email = ""
    vm.password = ""
    assert vm.validate_inputs() is False
    assert "required" in vm.error_message.lower()

    # Test malformed email
    vm.email = "not-an-email"
    vm.password = "password123"
    assert vm.validate_inputs() is False
    assert "invalid email" in vm.error_message.lower()