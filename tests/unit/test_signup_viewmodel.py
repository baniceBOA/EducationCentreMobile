import pytest
from app.viewmodels.signup_vm import SignupViewModel


def test_signup_empty_fields():
    vm = SignupViewModel(auth_service=None)
    vm.email = ""
    vm.password = ""
    vm.confirm_password = ""
    assert vm.validate_inputs() is False
    assert "required" in vm.error_message.lower()


def test_signup_invalid_email():
    vm = SignupViewModel(auth_service=None)
    vm.email = "not-an-email"
    vm.password = "password123"
    vm.confirm_password = "password123"
    assert vm.validate_inputs() is False
    assert "invalid email" in vm.error_message.lower()


def test_signup_password_mismatch():
    vm = SignupViewModel(auth_service=None)
    vm.email = "user@example.com"
    vm.password = "password123"
    vm.confirm_password = "different456"
    assert vm.validate_inputs() is False
    assert "do not match" in vm.error_message.lower()


def test_signup_password_too_short():
    vm = SignupViewModel(auth_service=None)
    vm.email = "user@example.com"
    vm.password = "short"
    vm.confirm_password = "short"
    assert vm.validate_inputs() is False
    assert "at least 6" in vm.error_message.lower()


def test_signup_valid_inputs():
    vm = SignupViewModel(auth_service=None)
    vm.email = "user@example.com"
    vm.password = "password123"
    vm.confirm_password = "password123"
    assert vm.validate_inputs() is True
    assert vm.error_message == ""

