from kivy.event import EventDispatcher
from kivy.properties import StringProperty, BooleanProperty, ObjectProperty
import re


class SignupViewModel(EventDispatcher):
    email = StringProperty("")
    password = StringProperty("")
    confirm_password = StringProperty("")
    auth_service = ObjectProperty(None)
    error_message = StringProperty("")
    is_loading = BooleanProperty(False)

    def __init__(self, auth_service, **kwargs):
        super().__init__(**kwargs)
        self.auth_service = auth_service

    def validate_inputs(self):
        if not self.email or not self.password or not self.confirm_password:
            self.error_message = "All fields are required"
            return False
        if not re.match(r"[^@]+@[^@]+\.[^@]+", self.email):
            self.error_message = "Invalid email format"
            return False
        if self.password != self.confirm_password:
            self.error_message = "Passwords do not match"
            return False
        if len(self.password) < 6:
            self.error_message = "Password must be at least 6 characters"
            return False
        return True

    def attempt_signup(self, success_callback):
        if not self.validate_inputs():
            return

        self.is_loading = True
        if self.auth_service.signup(self.email, self.password):
            success_callback()
        else:
            self.error_message = "Signup failed. Email may already be in use."
        self.is_loading = False

