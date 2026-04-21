from kivy.event import EventDispatcher
from kivy.properties import StringProperty, BooleanProperty, ObjectProperty
import re

class LoginViewModel(EventDispatcher):
    email = StringProperty("")
    password = StringProperty("")
    auth_service = ObjectProperty(None)
    error_message = StringProperty("")
    is_loading = BooleanProperty(False)

    def __init__(self, auth_service, **kwargs):
        super().__init__(**kwargs)
        self.auth_service = auth_service

    def validate_inputs(self):
        if not self.email or not self.password:
            self.error_message = "All fields are required"
            return False
        if not re.match(r"[^@]+@[^@]+\.[^@]+", self.email):
            self.error_message = "Invalid email format"
            return False
        return True

    def attempt_login(self, success_callback):
        if not self.validate_inputs():
            return
            
        self.is_loading = True
        # In production, this would be an async call
        if self.auth_service.login(self.email, self.password):
            success_callback()
        else:
            self.error_message = "Invalid email or password"
        self.is_loading = False